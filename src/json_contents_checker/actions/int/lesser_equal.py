from __future__ import annotations
from typing import TYPE_CHECKING

from .action_int_interface import ActionIntInterface

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionIntLesserEqual(ActionIntInterface):

    def __init__(self, le: int) -> None:
        self._le = le

    def execute(self, key: str, value: int) -> None | CheckError:
        if value <= self._le: return None

        return {
            'key': key,
            'error': "int: lesser equal"
        }