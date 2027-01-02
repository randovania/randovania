from __future__ import annotations

import pytest

from randovania.game.game_enum import RandovaniaGame
from randovania.games.planets_zebeth.layout.planets_zebeth_configuration import PlanetsZebethConfiguration
from randovania.games.planets_zebeth.layout.preset_describer import describe_artifacts
from randovania.interface_common.preset_manager import PresetManager


@pytest.mark.parametrize(
    "preset_name",
    ["Starter Preset", "Starter Preset (Shuffle Keys)", "Starter Preset (Layout Changes)"],
)
def test_planets_zebeth_format_params(preset_name):
    # Setup
    presets = {
        preset.name: preset.get_preset()
        for preset in PresetManager(None).presets_for_game(RandovaniaGame.METROID_PLANETS_ZEBETH)
    }
    preset = presets[preset_name]
    assert isinstance(preset.configuration, PlanetsZebethConfiguration)

    # Run
    result = RandovaniaGame.METROID_PLANETS_ZEBETH.data.layout.preset_describer.format_params(preset.configuration)

    dna_where = [text for d in describe_artifacts(preset.configuration.artifacts) for text, _ in d.items()]

    expected_result = {
        "Game Changes": ["Missiles need Launcher"],
        "Gameplay": ["Starts at Brinstar - Maru Mari Hall"],
        "Goal": dna_where,
        "Pickup Pool": ["Size: 42 of 42", "Unmodified starting pickup"],
        "Logic Settings": ["All tricks disabled"],
    }
    if preset.configuration.remove_upper_blocks_morph_tunnel_the_overhang:
        expected_result["Game Changes"].append("Remove upper blocks of the morph tunnel in Brinstar - The Overhang")

    # Assert
    assert dict(result) == expected_result
