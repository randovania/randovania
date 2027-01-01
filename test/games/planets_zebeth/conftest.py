from __future__ import annotations

import pytest

from randovania.game.game_enum import RandovaniaGame
from randovania.games.planets_zebeth.layout.planets_zebeth_configuration import PlanetsZebethConfiguration


@pytest.fixture
def planets_zebeth_configuration(preset_manager) -> PlanetsZebethConfiguration:
    configuration = (
        preset_manager.default_preset_for_game(RandovaniaGame.METROID_PLANETS_ZEBETH).get_preset().configuration
    )
    assert isinstance(configuration, PlanetsZebethConfiguration)
    return configuration
