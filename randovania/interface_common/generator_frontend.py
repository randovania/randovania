from __future__ import annotations

import asyncio
import multiprocessing
import operator
from concurrent.futures import Future, ProcessPoolExecutor
from typing import TYPE_CHECKING, Any

from randovania import monitoring
from randovania.generator import generator
from randovania.interface_common.preset_manager import PresetManager
from randovania.layout.base.dock_weakness_distributor_configuration import DockWeaknessDistributorMode
from randovania.layout.base.trick_level import LayoutTrickLevel
from randovania.lib.status_update_lib import ConstantPercentageCallback, ProgressUpdateCallable
from randovania.resolver import debug

if TYPE_CHECKING:
    import sys
    from collections.abc import Callable

    from randovania.interface_common.options import Options
    from randovania.layout.generator_parameters import GeneratorParameters
    from randovania.layout.layout_description import LayoutDescription

    if sys.platform == "win32":
        from multiprocessing.connection import PipeConnection as Connection
    else:
        from multiprocessing.connection import Connection

export_busy = False


def generate_layout(
    options: Options,
    parameters: GeneratorParameters,
    progress_update: ProgressUpdateCallable,
    retries: int | None = None,
    world_names: list[str] | None = None,
) -> LayoutDescription:
    """
    Creates a LayoutDescription for the configured permalink
    :param options:
    :param parameters:
    :param progress_update:
    :param retries:
    :param world_names:
    :return:
    """
    with monitoring.start_transaction(op="task", name="generate_layout") as span:
        games = {preset.game.short_name for preset in parameters.presets}
        span.set_attribute("num_worlds", parameters.world_count)
        span.set_attribute("game", next(iter(games)) if len(games) == 1 else "cross-game")
        span.set_attribute("amount_of_games", len(games))
        span.set_attribute("unique_games", str(sorted(set(games))))
        span.set_attribute("attempts", retries if retries is not None else generator.DEFAULT_ATTEMPTS)
        span.set_attribute("validate_after", options.advanced_validate_seed_after)
        span.set_attribute(
            "dock_rando",
            any(
                preset.configuration.dock_weakness_distributor.is_any_type_mode(
                    DockWeaknessDistributorMode.INDIVIDUAL_DOCK
                )
                for preset in parameters.presets
            ),
        )
        span.set_attribute(
            "minimal_logic", any(preset.configuration.trick_level.minimal_logic for preset in parameters.presets)
        )
        if len(games) == 1:
            manager = PresetManager(None)
            preset = parameters.get_preset(0)
            if manager.is_included_preset_uuid(preset.uuid):
                span.set_attribute("builtin_preset", f"{preset.name} ({preset.game.short_name})")

        for preset in parameters.presets:
            tag_name_to_trick = {
                "generation_trick_amount_disabled": LayoutTrickLevel.DISABLED,
                "generation_trick_amount_beginner": LayoutTrickLevel.BEGINNER,
                "generation_trick_amount_intermediate": LayoutTrickLevel.INTERMEDIATE,
                "generation_trick_amount_advanced": LayoutTrickLevel.ADVANCED,
                "generation_trick_amount_expert": LayoutTrickLevel.EXPERT,
                "generation_trick_amount_ludicrous": LayoutTrickLevel.LUDICROUS,
            }
            for tag_name, trick in tag_name_to_trick.items():
                monitoring.metrics.incr(
                    tag_name,
                    value=operator.countOf(preset.configuration.trick_level.specific_levels.values(), trick),
                    tags={"game": preset.game.short_name},
                )

        extra_args: dict[str, Any] = {
            "generator_params": parameters,
            "resolve_after_generation": options.advanced_validate_seed_after,
            "world_names": world_names,
        }
        if not options.advanced_timeout_during_generation:
            extra_args["resolver_timeout"] = None
        if retries is not None:
            extra_args["attempts"] = retries

        debug_level = debug.debug_level()
        if not parameters.spoiler:
            debug_level = debug.LogLevel.SILENT

        if options.advanced_generate_in_another_process:
            generator_function = generate_in_another_process
        else:
            generator_function = generate_in_host_process

        try:
            result = generator_function(
                status_update=ConstantPercentageCallback(progress_update, -1),
                debug_level=debug_level,
                extra_args=extra_args,
            )
            span.set_attribute("exception", "none")
            span.status = "ok"
            return result

        except (asyncio.CancelledError, ConnectionResetError) as err:
            span.set_attribute("exception", type(err).__name__)
            raise

        except Exception as err:
            span.set_attribute("exception", type(err).__name__)
            span.status = "error"
            raise


def _generate_layout_worker(
    output_pipe: Connection, debug_level: debug.LogLevel, extra_args: dict
) -> LayoutDescription:
    def status_update(message: str) -> None:
        output_pipe.send(message)
        if output_pipe.poll():
            raise RuntimeError(output_pipe.recv())

    debug.set_level(debug_level)
    return asyncio.run(generator.generate_and_validate_description(status_update=status_update, **extra_args))


def generate_in_another_process(
    status_update: Callable[[str], None],
    debug_level: debug.LogLevel,
    extra_args: dict,
) -> LayoutDescription:
    receiving_pipe, output_pipe = multiprocessing.Pipe(True)

    def on_done(_: Future[LayoutDescription]) -> None:
        output_pipe.send(None)

    with ProcessPoolExecutor(max_workers=1) as executor:
        future = executor.submit(_generate_layout_worker, output_pipe, debug_level, extra_args)
        future.add_done_callback(on_done)

        while not future.done():
            message = receiving_pipe.recv()
            if message is not None:
                try:
                    status_update(message)
                except Exception:
                    receiving_pipe.send("close")
                    raise

        return future.result()


def generate_in_host_process(
    status_update: Callable[[str], None],
    debug_level: debug.LogLevel,
    extra_args: dict,
) -> LayoutDescription:
    with debug.with_level(debug_level):
        return asyncio.run(generator.generate_and_validate_description(status_update=status_update, **extra_args))
