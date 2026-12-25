from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from randovania.games.factorio.gui.dialog.game_export_dialog import get_global_user_data_dir

if TYPE_CHECKING:
    from pathlib import Path

    import pytest_mock


@pytest.mark.parametrize(
    ("current_os", "expected"),
    [
        ("Darwin", ("Library", "Application Support", "factorio")),
        ("Linux", (".factorio",)),
    ],
)
def test_get_global_user_data_dir(
    current_os: str,
    expected: tuple[str, ...],
    tmp_path: Path,
    mocker: pytest_mock.MockerFixture,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    mocker.patch("platform.system", return_value=current_os)
    for variable in ("HOME", "USERPROFILE"):  # USERPROFILE is what Windows uses
        monkeypatch.setenv(variable, str(tmp_path))

    assert get_global_user_data_dir() == tmp_path.joinpath(*expected)
