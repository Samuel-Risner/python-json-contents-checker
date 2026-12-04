from __future__ import annotations
from typing import TYPE_CHECKING

from .action_int_interface import ActionIntInterface

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionIntGreater(ActionIntInterface):

    def __init__(self, g: int, err_msg: None|str) -> None:
        self._g = g
        self._err_msg = err_msg

    def execute(self, key: str, value: int) -> None | CheckError:
        if value > self._g: return None

        return {
            'key': key,
            'error': None if self._err_msg is None else self._err_msg.format(constraint=self._g)
        }