import shutil

import pytest

import randovania
from randovania.cli.commands import new_game


@pytest.mark.skipif(randovania.is_frozen(), reason="frozen executable doesn't have the game source files")
def test_copy_files_code_sets_source_only(tmp_path, monkeypatch):
    real_blank = new_game._GAMES_PATH.joinpath("blank")
    shutil.copytree(real_blank, tmp_path.joinpath("blank"))
    monkeypatch.setattr(new_game, "_GAMES_PATH", tmp_path)

    new_game.copy_files_code("TEST_GAME", "test_game", "Test", "Test Game")

    code = tmp_path.joinpath("test_game", "game_data.py").read_text()
    assert "DevelopmentState.SOURCE_ONLY" in code
    assert "DevelopmentState.STAGING" not in code


def test_replace_or_fail_raises_when_pattern_missing():
    assert new_game.replace_or_fail("a = 1", "a = 1", "a = 2", "test") == "a = 2"

    with pytest.raises(ValueError, match="Template is missing test"):
        new_game.replace_or_fail("a = 1", "b = 1", "b = 2", "test")
