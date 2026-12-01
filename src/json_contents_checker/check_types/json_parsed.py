from typing import Any

from .check_types_interface import CheckTypesInterface


class CheckTypeJsonParsed(CheckTypesInterface):

    # TODO: accept other type than dict for data
    def __init__(self, data: dict[str, Any]) -> None:
        self._data = data

    def get_value(self, key: str) -> None | Any:
        return self._data.get(key)