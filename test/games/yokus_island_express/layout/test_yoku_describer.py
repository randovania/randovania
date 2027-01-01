from __future__ import annotations

import dataclasses

import pytest

from randovania.game.game_enum import RandovaniaGame
from randovania.games.yokus_island_express.layout import YokuConfiguration
from randovania.layout.base.trick_level import LayoutTrickLevel


@pytest.mark.parametrize(
    ("starting_fruit", "expected_game_changes"),
    [
        (0, []),
        (50, ["Starting fruit: 50"]),
    ],
)
@pytest.mark.parametrize(
    ("required_beacons", "expected_goal"),
    [
        (0, "Beat the final boss"),
        (1, "Light 1 beacon, then beat the final boss"),
        (5, "Light 5 beacons, then beat the final boss"),
    ],
)
@pytest.mark.parametrize(
    ("tricks", "expected_logic"),
    [
        ({}, "All tricks disabled"),
        (
            {"Movement": LayoutTrickLevel.BEGINNER, "SlugSkip": LayoutTrickLevel.ADVANCED},
            "Enabled tricks: 3 at Disabled, Movement at Beginner, Slug Vacuum Skip at Advanced",
        ),
    ],
)
def test_yoku_format_params(
    preset_manager,
    starting_fruit: int,
    expected_game_changes: list[str],
    required_beacons: int,
    expected_goal: str,
    tricks: dict[str, LayoutTrickLevel],
    expected_logic: str,
) -> None:
    # Setup
    preset = preset_manager.default_preset_for_game(RandovaniaGame.YOKUS_ISLAND_EXPRESS).get_preset()
    assert isinstance(preset.configuration, YokuConfiguration)
    configuration = dataclasses.replace(
        preset.configuration,
        starting_fruit=starting_fruit,
        required_beacons=required_beacons,
        trick_level=dataclasses.replace(preset.configuration.trick_level, specific_levels=tricks),
    )

    # Run
    result = RandovaniaGame.YOKUS_ISLAND_EXPRESS.data.layout.preset_describer.format_params(configuration)

    # Assert
    assert dict(result) == {
        "Game Changes": expected_game_changes,
        "Gameplay": ["Starts at Intro - Landing"],
        "Goal": [expected_goal],
        "Logic Settings": [expected_logic],
        "Pickup Pool": [
            "Size: 242 of 249",
            "Starts with Boon of Plenty, Gorilla Woods Tracker, Marrow Hills Tracker, Ivory Peaks Tracker, "
            "Crystal Deeps Tracker, Scarab Tracker, Treasure Map",
        ],
    }
