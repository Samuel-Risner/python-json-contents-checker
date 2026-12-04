from __future__ import annotations
from typing import TYPE_CHECKING

from .action_str_interface import ActionStrInterface

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionStrNoChars(ActionStrInterface):

    def __init__(self, invalid_chars: str, err_msg: None|str) -> None:
        self._invalid_chars = invalid_chars
        self._err_msg = err_msg

    def execute(self, key: str, value: str) -> None | CheckError:
        for char in value:
            if char in self._invalid_chars:
                return {
                    'key': key,
                    'error': None if self._err_msg is None else self._err_msg.format(constraint=self._invalid_chars)
                }