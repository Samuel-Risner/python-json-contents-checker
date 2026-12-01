from __future__ import annotations
from typing import TYPE_CHECKING

from src.actions.str.action_str_interface import ActionStrInterface

if TYPE_CHECKING:
    from src.check_error import CheckError


class ActionStrMinLen(ActionStrInterface):

    def __init__(self, min_len: int) -> None:
        self._min_len = min_len

    def execute(self, key: str, value: str) -> None | CheckError:
        if len(value) < self._min_len: return {
            'key': key,
            'error': "str: min_len"
        }