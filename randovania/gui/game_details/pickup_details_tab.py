from __future__ import annotations

import collections
import functools
from typing import TYPE_CHECKING

from PySide6 import QtCore, QtGui, QtWidgets

from randovania.exporter import item_names
from randovania.game_description.db.pickup_node import PickupNode
from randovania.game_description.filtered_game_database_view import LayerFilteredGameDatabaseView
from randovania.gui.game_details.game_details_tab import GameDetailsTab
from randovania.gui.generated.pickup_details_tab_ui import Ui_PickupDetailsTab
from randovania.gui.lib import signal_handling
from randovania.gui.widgets.foldable import Foldable

if TYPE_CHECKING:
    from randovania.game.game_enum import RandovaniaGame
    from randovania.game_description.db.node_identifier import NodeIdentifier
    from randovania.game_description.game_database_view import GameDatabaseView
    from randovania.game_description.game_patches import GamePatches
    from randovania.game_description.resources.pickup_index import PickupIndex
    from randovania.interface_common.worlds_configuration import WorldsConfiguration
    from randovania.layout.base.base_configuration import BaseConfiguration


class PickupSpoilerGroupBox(Foldable):
    vertical_layout: QtWidgets.QVBoxLayout


class PickupSpoilerVerticalLayout(QtWidgets.QVBoxLayout):
    horizontal_layouts: list[PickupSpoilerRow]


class PickupSpoilerRow(QtWidgets.QHBoxLayout):
    label: QtWidgets.QLabel
    button: PickupSpoilerPushButton


class PickupSpoilerPushButton(QtWidgets.QPushButton):
    item_is_hidden: bool
    pickup_index: PickupIndex
    item_name: str
    row: PickupSpoilerRow
    location_world_index: int

    target_player: int | None = None
    player_names: dict[int, str] | None = None


def _show_pickup_spoiler(button: PickupSpoilerPushButton) -> None:
    if button.target_player is not None:
        assert button.player_names is not None
        label = f"{button.item_name} for {button.player_names[button.target_player]}"
    else:
        label = button.item_name
    button.setText(label)
    button.item_is_hidden = False


def _hide_pickup_spoiler(button: PickupSpoilerPushButton) -> None:
    button.setText("Hidden")
    button.item_is_hidden = True


class PickupDetailsTab(GameDetailsTab, Ui_PickupDetailsTab):
    pickup_spoiler_buttons: list[PickupSpoilerPushButton]
    pickup_spoiler_buttons_pickup_category: list[PickupSpoilerPushButton]
    _pickup_spoiler_region_to_group: dict[str, PickupSpoilerGroupBox]
    _pickup_spoiler_pickup_category_to_group: dict[str, PickupSpoilerGroupBox]
    is_view_by_pickup: bool

    def __init__(self, parent: QtWidgets.QWidget, game: RandovaniaGame) -> None:
        super().__init__(parent, game)
        self.root = QtWidgets.QWidget(parent)
        self.setupUi(self.root)

        self.pickup_spoiler_buttons = []
        self.pickup_spoiler_buttons_pickup_category = []
        self._pickup_spoiler_region_to_group = {}
        self._pickup_spoiler_pickup_category_to_group = {}
        self.is_view_by_pickup = True

        self.search_pickup_group.set_content_layout(self.search_pickup_layout)
        self.search_pickup_model = QtGui.QStandardItemModel(0, 4, self.root)
        self.search_pickup_model.setHorizontalHeaderLabels(["World", "Region", "Area", "Location"])
        self.search_pickup_proxy = QtCore.QSortFilterProxyModel(self.root)
        self.search_pickup_proxy.setSourceModel(self.search_pickup_model)
        self.search_pickup_proxy.setFilterKeyColumn(0)
        self.search_pickup_proxy.setFilterRole(QtCore.Qt.ItemDataRole.UserRole)
        self.search_pickup_view.setModel(self.search_pickup_proxy)

        self.pickup_spoiler_type_checkbox.setChecked(self.is_view_by_pickup)

        self.pickup_spoiler_pickup_combobox.currentTextChanged.connect(self._on_change_pickup_filter)
        self.pickup_spoiler_show_all_button.clicked.connect(self._toggle_show_all_pickup_spoiler)
        self.pickup_spoiler_type_checkbox.toggled.connect(self._toggle_display_by_pickup_category)
        signal_handling.on_combo(self.search_pickup_combo, self._show_location_for_pickup)

    def widget(self) -> QtWidgets.QWidget:
        return self.root

    def tab_title(self) -> str:
        return "Pickups"

    def update_content(
        self, configuration: BaseConfiguration, all_patches: list[GamePatches], players: WorldsConfiguration
    ) -> None:
        self._update_search_pickup_group(all_patches, players)

        patches = all_patches[players.world_index]
        pickup_names = {pickup.pickup.name for pickup in patches.pickup_assignment.values()}
        game_views: dict[int, LayerFilteredGameDatabaseView] = {}
        for patch in all_patches:
            game_views[patch.player_index] = LayerFilteredGameDatabaseView.create_for_configuration(
                patch.configuration.game_enum().game_description,
                patch.configuration,
            )
        game_view = game_views[players.world_index]

        self._create_pickup_spoilers(game_view)
        self._create_pickup_spoilers_by_pickup_category(all_patches, players.world_index)
        starting_node = game_view.node_by_identifier(patches.starting_location)

        extra_items = item_names.additional_starting_equipment(configuration, game_view, patches)

        self.spoiler_starting_location_label.setText(f"Starting Location: {starting_node.full_name(separator=' - ')}")
        self.spoiler_starting_items_label.setText(
            "Random Starting Items: {}".format(", ".join(extra_items) if extra_items else "None")
        )
        self._update_show_all_button_state()
        self._fill_pickup_combobox(pickup_names)

        for pickup_button in self.pickup_spoiler_buttons:
            pickup_target = patches.pickup_assignment.get(pickup_button.pickup_index)

            pickup_button.target_player = None
            if pickup_target is not None:
                pickup_button.item_name = pickup_target.pickup.name
                if players.is_multiworld:
                    pickup_button.target_player = pickup_target.world
                    pickup_button.player_names = players.world_names
            else:
                pickup_button.item_name = "Nothing"

            if not pickup_button.item_is_hidden:
                pickup_button.setText(pickup_button.item_name)

        for pickup_button in self.pickup_spoiler_buttons_pickup_category:
            pickup_view = game_views[pickup_button.location_world_index]
            pickup_node = pickup_view.node_from_pickup_index(pickup_button.pickup_index)

            pickup_button.target_player = None
            if pickup_view.area_from_node(pickup_node).is_single_pickup_in_area():
                node_identifier = pickup_node.identifier
                pickup_button.item_name = "/".join([node_identifier.region, node_identifier.area])
            else:
                pickup_button.item_name = pickup_node.full_name()
            if players.is_multiworld:
                pickup_button.target_player = pickup_button.location_world_index
                pickup_button.player_names = players.world_names

            if not pickup_button.item_is_hidden:
                pickup_button.setText(pickup_button.item_name)

        self._display_pickup_spoilers()

    def _create_pickup_spoilers(self, game_view: GameDatabaseView) -> None:
        for groups in self._pickup_spoiler_region_to_group.values():
            groups.deleteLater()

        self.pickup_spoiler_show_all_button.currently_show_all = True
        self.pickup_spoiler_buttons.clear()

        self._pickup_spoiler_region_to_group = {}
        nodes_in_region: dict[str, list[tuple[str, PickupIndex]]] = collections.defaultdict(list)

        for region, area, node in game_view.iterate_nodes_of_type(PickupNode):
            nodes_in_region[region.name].append((f"{area.name} - {node.name}", node.pickup_index))

        for region_name in sorted(nodes_in_region.keys()):
            group_box = PickupSpoilerGroupBox(self.pickup_spoiler_scroll_contents, title=region_name)
            vertical_layout = PickupSpoilerVerticalLayout()
            vertical_layout.setContentsMargins(8, 4, 8, 4)
            vertical_layout.setSpacing(2)
            group_box.vertical_layout = vertical_layout
            group_box.set_content_layout(vertical_layout)

            vertical_layout.horizontal_layouts = []
            self._pickup_spoiler_region_to_group[region_name] = group_box
            self.pickup_spoiler_scroll_content_layout.addWidget(group_box)

            for area_name, pickup_index in sorted(nodes_in_region[region_name], key=lambda it: it[0]):
                horizontal_layout = PickupSpoilerRow()
                horizontal_layout.setSpacing(2)

                label = QtWidgets.QLabel(group_box)
                label.setText(area_name)
                horizontal_layout.addWidget(label)
                horizontal_layout.label = label

                push_button = PickupSpoilerPushButton(group_box)
                push_button.setFlat(True)
                push_button.setText("Hidden")
                push_button.item_is_hidden = True
                push_button.pickup_index = pickup_index
                push_button.clicked.connect(functools.partial(self._toggle_pickup_spoiler, push_button))
                push_button.item_name = "Nothing was Set, ohno"
                push_button.row = horizontal_layout
                horizontal_layout.addWidget(push_button)
                horizontal_layout.button = push_button
                self.pickup_spoiler_buttons.append(push_button)

                group_box.vertical_layout.addLayout(horizontal_layout)
                group_box.vertical_layout.horizontal_layouts.append(horizontal_layout)

    def _create_pickup_spoilers_by_pickup_category(self, all_patches: list[GamePatches], world_index: int) -> None:
        for groups in self._pickup_spoiler_pickup_category_to_group.values():
            groups.deleteLater()

        self.pickup_spoiler_show_all_button.currently_show_all = True
        self.pickup_spoiler_buttons_pickup_category.clear()

        self._pickup_spoiler_pickup_category_to_group = {}
        pickups_in_pickup_category: dict[str, list[tuple[str, PickupIndex, int]]] = collections.defaultdict(list)

        for patches in all_patches:
            for index, target in patches.pickup_assignment.items():
                if target.world == world_index:
                    if target.pickup.show_in_credits_spoiler:
                        pickups_in_pickup_category[target.pickup.gui_category.long_name].append(
                            (target.pickup.name, index, patches.player_index)
                        )
                    else:
                        pickups_in_pickup_category["Minor Pickups"].append(
                            (target.pickup.name, index, patches.player_index)
                        )

        for category_name in sorted(pickups_in_pickup_category.keys()):
            group_box = PickupSpoilerGroupBox(self.pickup_spoiler_scroll_contents, title=category_name)
            vertical_layout = PickupSpoilerVerticalLayout()
            vertical_layout.setContentsMargins(8, 4, 8, 4)
            vertical_layout.setSpacing(2)
            group_box.vertical_layout = vertical_layout
            group_box.set_content_layout(vertical_layout)

            vertical_layout.horizontal_layouts = []
            self._pickup_spoiler_pickup_category_to_group[category_name] = group_box
            self.pickup_spoiler_scroll_content_layout.addWidget(group_box)

            for pickup_name, pickup_index, world in sorted(
                pickups_in_pickup_category[category_name], key=lambda it: it[0]
            ):
                horizontal_layout = PickupSpoilerRow()
                horizontal_layout.setSpacing(2)

                label = QtWidgets.QLabel(group_box)
                label.setText(pickup_name)
                horizontal_layout.addWidget(label)
                horizontal_layout.label = label

                push_button = PickupSpoilerPushButton(group_box)
                push_button.setFlat(True)
                push_button.setText("Hidden")
                push_button.item_is_hidden = True
                push_button.pickup_index = pickup_index
                push_button.location_world_index = world
                push_button.clicked.connect(functools.partial(self._toggle_pickup_spoiler, push_button))
                push_button.item_name = "Nothing was Set, ohno"
                push_button.row = horizontal_layout
                horizontal_layout.addWidget(push_button)
                horizontal_layout.button = push_button
                self.pickup_spoiler_buttons_pickup_category.append(push_button)

                group_box.vertical_layout.addLayout(horizontal_layout)
                group_box.vertical_layout.horizontal_layouts.append(horizontal_layout)

    def _display_pickup_spoilers(self) -> None:
        if self.is_view_by_pickup:
            spoiler_groups = self._pickup_spoiler_pickup_category_to_group
            pickup_names = {
                pickup_button.row.label.text() for pickup_button in self.pickup_spoiler_buttons_pickup_category
            }
        else:
            spoiler_groups = self._pickup_spoiler_region_to_group
            pickup_names = {pickup_button.item_name for pickup_button in self.pickup_spoiler_buttons}

        self.pickup_spoiler_scroll_contents.setUpdatesEnabled(False)
        for group_box in self._pickup_spoiler_region_to_group.values():
            group_box.hide()
        for group_box in self._pickup_spoiler_pickup_category_to_group.values():
            group_box.hide()

        for group_box in spoiler_groups.values():
            group_box.show()
        self.pickup_spoiler_scroll_contents.setUpdatesEnabled(True)

        self._fill_pickup_combobox(pickup_names)

    def _update_show_all_button_state(self) -> None:
        self.pickup_spoiler_show_all_button.currently_show_all = all(
            button.item_is_hidden for button in self.pickup_spoiler_buttons
        )
        if self.pickup_spoiler_show_all_button.currently_show_all:
            self.pickup_spoiler_show_all_button.setText(QtCore.QCoreApplication.translate("HistoryWindow", "Show All"))
        else:
            self.pickup_spoiler_show_all_button.setText(QtCore.QCoreApplication.translate("HistoryWindow", "Hide All"))

    def _toggle_pickup_spoiler(self, button: PickupSpoilerPushButton) -> None:
        if button.item_is_hidden:
            _show_pickup_spoiler(button)
        else:
            _hide_pickup_spoiler(button)
        self._update_show_all_button_state()

    def _toggle_show_all_pickup_spoiler(self) -> None:
        if self.pickup_spoiler_show_all_button.currently_show_all:
            action = _show_pickup_spoiler
        else:
            action = _hide_pickup_spoiler

        for button in self.pickup_spoiler_buttons + self.pickup_spoiler_buttons_pickup_category:
            action(button)

        self._update_show_all_button_state()

    def _on_change_pickup_filter(self, text: str) -> None:
        for button in self.pickup_spoiler_buttons + self.pickup_spoiler_buttons_pickup_category:
            visible = text == "None" or text == button.item_name or text == button.row.label.text()
            button.setVisible(visible)
            button.row.label.setVisible(visible)

    def _toggle_display_by_pickup_category(self, value: bool) -> None:
        self.is_view_by_pickup = value
        self._display_pickup_spoilers()

    def _update_search_pickup_group(self, all_patches: list[GamePatches], worlds_config: WorldsConfiguration) -> None:
        self.search_pickup_group.setVisible(worlds_config.is_multiworld)
        if not worlds_config.is_multiworld:
            return

        pickup_names = set()
        rows: list[tuple[str, str, NodeIdentifier]] = []

        for patches in all_patches:
            rl = patches.game.region_list
            for pickup_index, pickup_target in patches.pickup_assignment.items():
                if pickup_target.world == worlds_config.world_index:
                    node = rl.node_from_pickup_index(pickup_index)
                    rows.append(
                        (
                            pickup_target.pickup.name,
                            worlds_config.world_names[patches.player_index],
                            node.identifier,
                        )
                    )
                    pickup_names.add(pickup_target.pickup.name)

        self.search_pickup_model.setRowCount(len(rows))

        for i, (pickup_name, player_name, identifier) in enumerate(rows):
            player_item = QtGui.QStandardItem(player_name)
            player_item.setData(pickup_name, QtCore.Qt.ItemDataRole.UserRole)
            self.search_pickup_model.setItem(i, 0, player_item)
            self.search_pickup_model.setItem(i, 1, QtGui.QStandardItem(identifier.region))
            self.search_pickup_model.setItem(i, 2, QtGui.QStandardItem(identifier.area))
            self.search_pickup_model.setItem(i, 3, QtGui.QStandardItem(identifier.node))

        self.search_pickup_combo.clear()
        self.search_pickup_combo.addItem("Select pickup", None)
        for pickup_name in sorted(pickup_names):
            self.search_pickup_combo.addItem(pickup_name, pickup_name)

    def _show_location_for_pickup(self, target: str | None) -> None:
        if target is None:
            self.search_pickup_proxy.setFilterFixedString("<@NOT PRESENT@>")
        else:
            self.search_pickup_proxy.setFilterRegularExpression(f"^{target}$")

    def _fill_pickup_combobox(self, pickup_names: set[str]) -> None:
        self.pickup_spoiler_pickup_combobox.clear()
        self.pickup_spoiler_pickup_combobox.addItem("None")
        for pickup_name in sorted(pickup_names):
            self.pickup_spoiler_pickup_combobox.addItem(pickup_name)
