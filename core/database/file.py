from typing import Any

from core.database.database import Database


class FileDatabase(Database):
    def __init__(self, path: str):
        self.path = path

    def many(self) -> list[Any]:
        with open(self.path) as file:
            lines = file.readlines()
        return lines

    def add(self, obj: dict[str, Any]):
        ...

    def update(self, obj: dict[str, Any]):
        ...

    def delete(self, obj: dict[str, Any]):
        ...
