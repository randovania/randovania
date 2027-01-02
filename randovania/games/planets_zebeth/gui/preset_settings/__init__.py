from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from randovania.gui.lib.window_manager import WindowManager
    from randovania.interface_common.preset_editor import PresetEditor


def preset_tabs(editor: PresetEditor, window_manager: WindowManager) -> list[type]:
    from randovania.games.planets_zebeth.gui.preset_settings.planets_zebeth_goal_tab import PresetPlanetsZebethGoal
    from randovania.games.planets_zebeth.gui.preset_settings.planets_zebeth_patches_tab import (
        PresetPlanetsZebethPatches,
    )
    from randovania.games.planets_zebeth.gui.preset_settings.planets_zebeth_pool_tab import (
        PlanetsZebethPresetPickupPool,
    )
    from randovania.games.planets_zebeth.gui.preset_settings.planets_zebeth_room_design_tab import (
        PresetPlanetsZebethRoomDesign,
    )
    from randovania.gui.preset_settings.location_pool_tab import PresetLocationPool
    from randovania.gui.preset_settings.starting_area_tab import PresetStartingArea
    from randovania.gui.preset_settings.trick_level_tab import PresetTrickLevel

    return [
        PresetTrickLevel,
        PresetLocationPool,
        PresetPlanetsZebethGoal,
        PlanetsZebethPresetPickupPool,
        PresetStartingArea,
        PresetPlanetsZebethRoomDesign,
        PresetPlanetsZebethPatches,
    ]
