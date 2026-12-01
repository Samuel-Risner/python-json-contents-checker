from __future__ import annotations
from typing import TYPE_CHECKING

from .action_int_interface import ActionIntInterface

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionIntGreater(ActionIntInterface):

    def __init__(self, g: int) -> None:
        self._g = g

    def execute(self, key: str, value: int) -> None | CheckError:
        if value > self._g: return None

        return {
            'key': key,
            'error': "int: greater"
        }