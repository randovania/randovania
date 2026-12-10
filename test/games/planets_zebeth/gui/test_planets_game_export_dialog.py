from __future__ import annotations

from pathlib import Path
from unittest.mock import call

import pytest
from PySide6 import QtCore

from randovania.games.planets_zebeth.exporter.game_exporter import PlanetsZebethGameExportParams
from randovania.games.planets_zebeth.exporter.options import PlanetsZebethPerGameOptions
from randovania.games.planets_zebeth.gui.dialog.game_export_dialog import (
    YYC_ERROR_MESSAGE,
    PlanetsZebethGameExportDialog,
)
from randovania.games.planets_zebeth.layout.planets_zebeth_cosmetic_patches import PlanetsZebethCosmeticPatches


def test_on_input_file_button(skip_qtbot, tmp_path, mocker, planets_zebeth_configuration, options):
    # Setup
    tmp_path.joinpath("existing.win").write_bytes(b"foo")
    tmp_path.joinpath("existing-folder").mkdir()
    tmp_path.joinpath("existing-folder2").mkdir()

    # existing-folder will correspond to YYC version
    for p in [
        # Required to check it's 1.27g version, on later versions it doesn't exist
        ("execute_shell_simple.dll",),
        # YYC version of DialogModule.dll
        ("libdlgmod_x64.dll",),
        # Required by every versions
        ("data.win",),
        # Executable of the game, this is the name used in 1.27g version (VM or YYC)
        ("Metroid Planets v1.27g.exe",),
    ]:
        tmp_path.joinpath("existing-folder", *p).parent.mkdir(parents=True, exist_ok=True)
        tmp_path.joinpath("existing-folder", *p).touch()

    # existing-folder2 will correspond to VM version
    for p in [
        # Required to check it's 1.27g version, on later versions it doesn't exist
        ("execute_shell_simple.dll",),
        # VM version of libdlgmod_x64.dll
        ("DialogModule.dll",),
        # Required by every versions
        ("data.win",),
        # Executable of the game, this is the name used in 1.27g version (VM or YYC)
        ("Metroid Planets v1.27g.exe",),
    ]:
        tmp_path.joinpath("existing-folder2", *p).parent.mkdir(parents=True, exist_ok=True)
        tmp_path.joinpath("existing-folder2", *p).touch()

    mock_prompt = mocker.patch(
        "randovania.gui.lib.common_qt_lib.prompt_user_for_vanilla_input_file",
        autospec=True,
        side_effect=[
            None,
            tmp_path.joinpath("missing-folder"),
            tmp_path.joinpath("existing.win"),
            tmp_path.joinpath("existing-folder"),
            tmp_path.joinpath("existing-folder2"),
            tmp_path.joinpath("missing2-folder"),
        ],
    )

    with options:
        options.set_per_game_options(
            PlanetsZebethPerGameOptions(
                cosmetic_patches=PlanetsZebethCosmeticPatches.default(),
                input_path=None,
            )
        )

    window = PlanetsZebethGameExportDialog(options, planets_zebeth_configuration, "MyHash", True, [])
    # Empty text field is an error
    assert window.input_folder_edit.text() == ""
    assert window.input_folder_edit.has_error
    assert window.input_folder_error_label.text() == ""

    # Cancelling doesn't change the value
    skip_qtbot.mouseClick(window.input_folder_button, QtCore.Qt.MouseButton.LeftButton)
    assert window.input_folder_edit.text() == ""
    assert window.input_folder_edit.has_error
    assert window.input_folder_error_label.text() == ""

    # A path that doesn't exist is an error
    skip_qtbot.mouseClick(window.input_folder_button, QtCore.Qt.MouseButton.LeftButton)
    assert window.input_folder_edit.text() == str(tmp_path.joinpath("missing-folder"))
    assert window.input_folder_edit.has_error
    assert window.input_folder_error_label.text() == ""

    # The path must be a directory, not a file
    skip_qtbot.mouseClick(window.input_folder_button, QtCore.Qt.MouseButton.LeftButton)
    assert window.input_folder_edit.text() == str(tmp_path.joinpath("existing.win"))
    assert window.input_folder_edit.has_error
    assert window.input_folder_error_label.text() == ""

    # A valid path, but this is YYC version!
    skip_qtbot.mouseClick(window.input_folder_button, QtCore.Qt.MouseButton.LeftButton)
    assert window.input_folder_edit.text() == str(tmp_path.joinpath("existing-folder"))
    assert window.input_folder_edit.has_error
    assert window.input_folder_error_label.text() == YYC_ERROR_MESSAGE

    # A valid path and this is VM version!
    skip_qtbot.mouseClick(window.input_folder_button, QtCore.Qt.MouseButton.LeftButton)
    assert window.input_folder_edit.text() == str(tmp_path.joinpath("existing-folder2"))
    assert not window.input_folder_edit.has_error
    assert window.input_folder_error_label.text() == ""

    # Another invalid path
    skip_qtbot.mouseClick(window.input_folder_button, QtCore.Qt.MouseButton.LeftButton)
    assert window.input_folder_edit.text() == str(tmp_path.joinpath("missing2-folder"))
    assert window.input_folder_edit.has_error
    assert window.input_folder_error_label.text() == ""

    mock_prompt.assert_has_calls(
        [
            call(window, [""], existing_file=None),
            call(window, [""], existing_file=None),
            call(window, [""], existing_file=None),
            call(window, [""], existing_file=None),
            call(window, [""], existing_file=tmp_path.joinpath("existing-folder")),
            call(window, [""], existing_file=tmp_path.joinpath("existing-folder2")),
        ]
    )


@pytest.mark.parametrize("has_output_dir", [False, True])
def test_on_output_file_button_exists(skip_qtbot, tmp_path, mocker, has_output_dir, options):
    # Setup
    mock_prompt = mocker.patch("randovania.gui.lib.common_qt_lib.prompt_user_for_output_file", autospec=True)

    if has_output_dir:
        output_directory = tmp_path.joinpath("output_path")
        expected_default_name = str(tmp_path.joinpath("output_path"))
        output_directory.mkdir()
    else:
        output_directory = None
        expected_default_name = "Planets Zebeth Randomizer"

    with options:
        options.set_per_game_options(
            PlanetsZebethPerGameOptions(
                cosmetic_patches=PlanetsZebethCosmeticPatches.default(),
                output_path=output_directory,
            )
        )

    window = PlanetsZebethGameExportDialog(options, {}, "MyHash", True, [])
    mock_prompt.return_value = tmp_path.joinpath("foo", "game.iso")

    # Run
    skip_qtbot.mouseClick(window.output_folder_button, QtCore.Qt.MouseButton.LeftButton)

    # Assert
    mock_prompt.assert_called_once_with(window, expected_default_name, [""])
    assert window.output_folder_edit.text() == str(tmp_path.joinpath("foo", "game.iso"))
    assert tmp_path.joinpath("foo").is_dir()


def test_on_output_file_button_cancel(skip_qtbot, tmpdir, mocker, options):
    # Setup
    mock_prompt = mocker.patch("randovania.gui.lib.common_qt_lib.prompt_user_for_output_file", autospec=True)

    with options:
        options.set_per_game_options(
            PlanetsZebethPerGameOptions(
                cosmetic_patches=PlanetsZebethCosmeticPatches.default(),
                output_path=None,
            )
        )

    window = PlanetsZebethGameExportDialog(options, {}, "MyHash", True, [])
    mock_prompt.return_value = None

    # Run
    skip_qtbot.mouseClick(window.output_folder_button, QtCore.Qt.MouseButton.LeftButton)

    # Assert
    mock_prompt.assert_called_once_with(window, "Planets Zebeth Randomizer", [""])
    assert window.output_folder_edit.text() == ""


def test_save_options(skip_qtbot, tmp_path, options):
    window = PlanetsZebethGameExportDialog(options, {}, "MyHash", True, [])
    window.output_folder_edit.setText("somewhere/foo")

    # Run
    window.save_options()

    # Assert
    assert options.per_game_options(PlanetsZebethPerGameOptions).output_path == Path("somewhere/foo")


@pytest.mark.parametrize("save_spoiler", [False, True])
def test_get_game_export_params(skip_qtbot, tmp_path, save_spoiler: bool, options):
    # Setup
    with options:
        options.auto_save_spoiler = True
        options.set_per_game_options(
            PlanetsZebethPerGameOptions(
                cosmetic_patches=PlanetsZebethCosmeticPatches.default(),
                input_path=tmp_path.joinpath("input"),
                output_path=tmp_path.joinpath("output"),
            )
        )
    window = PlanetsZebethGameExportDialog(options, {}, "MyHash", True, [])

    # Run
    result = window.get_game_export_params()

    # Assert
    assert result == PlanetsZebethGameExportParams(
        spoiler_output=tmp_path.joinpath("output", "spoiler.rdvgame"),
        input_path=tmp_path.joinpath("input"),
        output_path=tmp_path.joinpath("output"),
    )
