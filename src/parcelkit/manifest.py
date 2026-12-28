"""The list of parcels that a driver takes along."""


class Manifest:
    """Parcels for one driver."""

    def __init__(self, driver: str, parcels: list[str] | None = None) -> None:
        self.driver = driver
        self.parcels = [] if parcels is None else parcels

    def load(self, parcel: str) -> None:
        if parcel in self.parcels:
            raise ValueError(f"{parcel} is already loaded")
        self.parcels.append(parcel)

    def unload(self, parcel: str) -> None:
        self.parcels.remove(parcel)

    def __len__(self) -> int:
        return len(self.parcels)
