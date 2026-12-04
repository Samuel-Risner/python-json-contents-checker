from __future__ import annotations
from typing import TYPE_CHECKING

from .action_int_interface import ActionIntInterface

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionIntLesser(ActionIntInterface):

    def __init__(self, l: int, err_msg: None|str) -> None:
        self._l = l
        self._err_msg = err_msg

    def execute(self, key: str, value: int) -> None | CheckError:
        if value < self._l: return None
        
        return {
            'key': key,
            'error': None if self._err_msg is None else self._err_msg.format(constraint=self._l)
        }