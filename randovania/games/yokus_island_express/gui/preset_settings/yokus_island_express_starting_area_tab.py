from __future__ import annotations

from typing import TYPE_CHECKING

from randovania.games.yokus_island_express.layout import YokuConfiguration
from randovania.gui.preset_settings.starting_area_tab import PresetStartingArea

if TYPE_CHECKING:
    from PySide6 import QtWidgets


class PresetYokuStartingArea(PresetStartingArea[YokuConfiguration]):
    starting_area_quick_fill_save_spot: QtWidgets.QPushButton

    def create_quick_fill_buttons(self) -> None:
        super().create_quick_fill_buttons()
        self.starting_area_quick_fill_save_spot = self._quick_fill_button(
            "Save Spots",
            self._starting_location_on_select_save_spot,
        )

    @property
    def quick_fill_description(self) -> str:
        return super().quick_fill_description + "<br/>Save Spots: All areas with a Save Spot."

    def _starting_location_on_select_save_spot(self) -> None:
        save_spots = [
            node.identifier
            for node in self.game_description.region_list.iterate_nodes()
            if node.name == "Save Spot" and node.valid_starting_location
        ]

        with self._editor as editor:
            editor.set_configuration_field(
                "starting_location", editor.configuration.starting_location.with_elements(save_spots, self.game_enum)
            )
