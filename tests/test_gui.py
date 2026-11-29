import pytest

from msi_monitor import i18n
from msi_monitor.errors import VerificationFailed
from msi_monitor.profile import MPG341CX, PROFILES


@pytest.fixture
def gui():
    """The GUI module; skipped only when the optional PySide6 dependency is not installed."""
    pytest.importorskip("PySide6")
    from msi_monitor import gui

    return gui


@pytest.mark.parametrize("lang", i18n.LANGUAGES)
def test_every_feature_has_a_label_and_tooltip(lang):
    for profile in PROFILES:
        for name in profile.features:
            assert i18n.label(lang, name) != name, (lang, name)
            assert i18n.tip(lang, name), (lang, name)


def test_ui_strings_exist_in_every_language():
    for lang in i18n.LANGUAGES:
        assert set(i18n.UI[lang]) == set(i18n.UI["en"]), lang


def test_unknown_language_falls_back_to_english():
    assert i18n.ui("xx", "reload") == "Reload"
    assert i18n.label("xx", "brightness") == "Brightness"


def test_every_feature_is_placed_in_a_tab(gui):
    placed = {name for _, names in gui.TABS for name in names}
    for profile in PROFILES:
        assert set(profile.features) <= placed, profile.slug


def test_worker_reports_a_failed_read_back_as_not_applied(gui, monkeypatch):
    class FakeController:
        def __init__(self, profile):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            pass

        def change_feature(self, *_args):
            raise VerificationFailed("requested 5, read back 70")

        def read_feature(self, _name):
            return 70

    monkeypatch.setattr(gui, "Controller", FakeController)
    worker = gui.Worker(MPG341CX)
    changes = []
    worker.changed.connect(lambda *change: changes.append(change))

    worker.change("contrast", "5", False)

    assert changes == [("contrast", 70, "not_applied", "requested 5, read back 70")]
