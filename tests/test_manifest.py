import pytest

from parcelkit.manifest import Manifest


def test_load_and_unload():
    manifest = Manifest("Ada", ["P-1"])
    manifest.load("P-2")
    manifest.unload("P-1")
    assert manifest.parcels == ["P-2"]
    assert len(manifest) == 1


def test_a_parcel_is_loaded_once():
    manifest = Manifest("Ada", ["P-1"])
    with pytest.raises(ValueError, match="already loaded"):
        manifest.load("P-1")
