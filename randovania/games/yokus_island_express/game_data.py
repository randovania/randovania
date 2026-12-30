from __future__ import annotations

import typing

import randovania.game.data
import randovania.game.development_state
import randovania.game.game_test_data
import randovania.game.generator
import randovania.game.gui
import randovania.game.hints
import randovania.game.layout
import randovania.game.web_info
from randovania.games.yokus_island_express import layout
from randovania.games.yokus_island_express.db_integrity import find_yoku_db_errors

if typing.TYPE_CHECKING:
    from randovania.exporter.game_exporter import GameExporter
    from randovania.exporter.patch_data_factory import PatchDataFactory
    from randovania.interface_common.options import PerGameOptions


def _options() -> type[PerGameOptions]:
    from randovania.games.yokus_island_express.exporter.options import YokuPerGameOptions

    return YokuPerGameOptions


def _gui() -> randovania.game.gui.GameGui:
    from randovania.games.yokus_island_express import gui

    return randovania.game.gui.GameGui(
        game_tab=gui.YokuGameTabWidget,
        tab_provider=gui.preset_tabs,
        cosmetic_dialog=None,
        export_dialog=gui.YokuGameExportDialog,
        spoiler_visualizer=(),
    )


def _generator() -> randovania.game.generator.GameGenerator:
    from randovania.games.yokus_island_express import generator
    from randovania.generator.filler.weights import ActionWeights

    return randovania.game.generator.GameGenerator(
        pickup_pool_creator=generator.pool_creator,
        bootstrap=generator.YokuBootstrap(),
        base_patches_factory=generator.YokuBasePatchesFactory(),
        action_weights=ActionWeights(),
    )


def _hints() -> randovania.game.hints.GameHints:
    from randovania.generator.hint_distributor import AllJokesHintDistributor

    return randovania.game.hints.GameHints(
        hint_distributor=AllJokesHintDistributor(),
        specific_pickup_hints={},
    )


def _patch_data_factory() -> type[PatchDataFactory]:
    from randovania.games.yokus_island_express.exporter.patch_data_factory import YokuPatchDataFactory

    return YokuPatchDataFactory


def _exporter() -> GameExporter:
    from randovania.games.yokus_island_express.exporter.game_exporter import YokuGameExporter

    return YokuGameExporter()


def _hash_words() -> list[str]:
    from randovania.games.yokus_island_express.hash_words import HASH_WORDS

    return HASH_WORDS


def _test_data() -> randovania.game.game_test_data.GameTestData:
    return randovania.game.game_test_data.GameTestData(
        expected_seed_hash="II6S4M3A",
    )


game_data: randovania.game.data.GameData = randovania.game.data.GameData(
    short_name="Yoku",
    long_name="Yoku's Island Express",
    development_state=randovania.game.development_state.DevelopmentState.STAGING,
    presets=[
        "starter_preset.rdvpreset",
        "beacon_hunt.rdvpreset",
    ],
    faq=[
        (
            "Which versions of the game are supported?",
            "The PC versions from Epic, GOG and Steam, each in its current version. Console versions are not "
            "supported.",
        ),
        (
            "How do I play on Linux or the Steam Deck?",
            "Run the Windows version through Proton and tell it to load the mod's xinput9_1_0.dll instead of its own. "
            'On Steam, put this into the game\'s launch options: WINEDLLOVERRIDES="xinput9_1_0=n,b" %command%. '
            "In Heroic or Lutris, add the environment variable WINEDLLOVERRIDES with the value xinput9_1_0=n,b. "
            "Without it the game starts normally, but the mod is not loaded.",
        ),
        (
            "How do I start a seed?",
            "Export the seed to your game folder and launch the game. Pick an empty save slot and choose "
            "'Start Randovania Seed'. The entry shows the seed's hash, so you can check that it is the right one.",
        ),
        (
            "What is the goal?",
            "Beat the final boss. If the preset requires beacons, Nim only starts the ceremony that leads to the "
            "final boss once that many Wickerling beacons are lit. Each beacon takes 10 Wickerlings.",
        ),
        (
            "Can I warp somewhere?",
            "Open the pause menu and choose 'Warp to Start'. After you confirm, the game saves and takes you back "
            "to where the seed started. 'Warp to Village' works the same way and takes you to the save point on "
            "the right side of the village, below Rinri, once you have reached it. Your items, fruit and collected "
            "locations are kept.",
        ),
        (
            "How is this different from the game's own randomizer?",
            "The game's own randomizer is the base, with some additions. Tunguska rewards you for cleaning all six "
            "Sootlings, which adds one more location. When an NPC gives you an item, they mention its category "
            "rather than the item they would give in the original game. The Traitor Spirit quest is shortened to "
            "5 drains instead of 50. A preset can require a number of lit beacons before the final boss. The pause "
            "menu gains 'Warp to Start' and 'Warp to Village'. Some NPC lines that no longer fit a randomized game "
            "are fixed. A location can also hold Nothing, or in multiworld another player's item. The game's text "
            "is always in English.",
        ),
        (
            "How do I remove the mod?",
            "Delete xinput9_1_0.dll and the open-yoku-rando folder from the game folder. The game's own files are "
            "not changed.",
        ),
    ],
    defaults_available_in_game_sessions=randovania.is_dev_version(),
    web_info=randovania.game.web_info.GameWebInfo(
        what_can_randomize=(
            "All 249 locations",
            "Abilities, keys, quest items, trackers, wallet upgrades, Wickerlings and fruit",
            "Starting locations",
        ),
        need_to_play=("Yoku's Island Express for PC (GOG/Steam/Epic)",),
    ),
    hash_words=_hash_words(),
    layout=randovania.game.layout.GameLayout(
        configuration=layout.YokuConfiguration,
        cosmetic_patches=layout.YokuCosmeticPatches,
        preset_describer=layout.YokuPresetDescriber(),
    ),
    options=_options,
    gui=_gui,
    generator=_generator,
    hints=_hints,
    patch_data_factory=_patch_data_factory,
    exporter=_exporter,
    test_data=_test_data,
    reject_undocumented_tricks_in_database=True,
    multiple_start_nodes_per_area=True,
    logic_db_integrity=find_yoku_db_errors,
)
