from __future__ import annotations
from typing import TYPE_CHECKING

from .action_str_interface import ActionStrInterface

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionStrOnlyChars(ActionStrInterface):

    def __init__(self, valid_chars: str, err_msg: None|str) -> None:
        self._valid_chars = valid_chars
        self._err_msg = err_msg

    def execute(self, key: str, value: str) -> None | CheckError:
        for char in value:
            if char not in self._valid_chars:
                return {
                    'key': key,
                    'error': None if self._err_msg is None else self._err_msg.format(constraint=self._valid_chars)
                }