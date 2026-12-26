
from parcelkit.manifest import Manifest


def test_new_manifest_is_empty():
    """A new Manifest should start with no parcels."""
    first = Manifest("Ada")
    first.load("P-1")
    second = Manifest("Ben")
    # The new manifest should not inherit parcels from the previous one.
    assert second.parcels == []
