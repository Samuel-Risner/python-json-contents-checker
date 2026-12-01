from __future__ import annotations
from typing import TYPE_CHECKING

from .action_int_interface import ActionIntInterface

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionIntLesser(ActionIntInterface):

    def __init__(self, l: int) -> None:
        self._l = l

    def execute(self, key: str, value: int) -> None | CheckError:
        if value < self._l: return None
        
        return {
            'key': key,
            'error': "int: lesser"
        }