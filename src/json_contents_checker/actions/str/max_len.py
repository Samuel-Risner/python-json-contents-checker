from __future__ import annotations
from typing import TYPE_CHECKING

from .action_str_interface import ActionStrInterface

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionStrMaxLen(ActionStrInterface):

    def __init__(self, max_len: int, err_msg: None|str) -> None:
        self._max_len = max_len
        self._err_msg = err_msg

    def execute(self, key: str, value: str) -> None | CheckError:
        if len(value) > self._max_len: return {
            'key': key,
            'error': None if self._err_msg is None else self._err_msg.format(constraint=self._max_len)
        }