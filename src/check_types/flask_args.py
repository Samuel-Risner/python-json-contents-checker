from typing import Any

from src.check_types.check_types_interface import CheckTypesInterface


class CheckTypeFlaskArgs(CheckTypesInterface):

    def __init__(self, data: dict[str, str]) -> None:
        self._data = data

    def get_value(self, key: str) -> None | Any:
        self._data.get(key)