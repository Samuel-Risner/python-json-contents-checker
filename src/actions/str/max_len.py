from __future__ import annotations
from typing import TYPE_CHECKING

from src.actions.str.action_str_interface import ActionStrInterface

if TYPE_CHECKING:
    from src.check_error import CheckError


class ActionStrMaxLen(ActionStrInterface):

    def __init__(self, max_len: int) -> None:
        self._max_len = max_len

    def execute(self, key: str, value: str) -> None | CheckError:
        if len(value) < self._max_len: return {
            'key': key,
            'error': "str: max_len"
        }