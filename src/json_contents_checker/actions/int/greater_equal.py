from __future__ import annotations
from typing import TYPE_CHECKING

from .action_int_interface import ActionIntInterface

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionIntGreaterEqual(ActionIntInterface):

    def __init__(self, ge: int) -> None:
        self._ge = ge

    def execute(self, key: str, value: int) -> None | CheckError:
        if value >= self._ge: return None

        
        return {
            'key': key,
            'error': "int: greater equal"
        }