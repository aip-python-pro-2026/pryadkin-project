from typing import Protocol, Any


class Database(Protocol):
    def many(self) -> list[Any]:
        ...

    def add(self, obj: dict[str, Any]):
        ...

    def update(self, obj: dict[str, Any]):
        ...

    def delete(self, obj: dict[str, Any]):
        ...
