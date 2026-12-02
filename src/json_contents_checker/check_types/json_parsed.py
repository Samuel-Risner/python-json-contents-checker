from typing import Any

from .check_types_interface import CheckTypesInterface


class CheckTypeJsonParsed(CheckTypesInterface):

    def __init__(self, data: Any) -> None:
        self._data: dict[Any, Any] = data if isinstance(data, dict) else {}

    def get_value(self, key: str) -> None | Any:
        return self._data.get(key)