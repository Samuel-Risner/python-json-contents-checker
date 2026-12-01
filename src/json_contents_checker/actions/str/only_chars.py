from __future__ import annotations
from typing import TYPE_CHECKING

from .action_str_interface import ActionStrInterface

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionStrOnlyChars(ActionStrInterface):

    def __init__(self, valid_chars: str) -> None:
        self._valid_chars = valid_chars

    def execute(self, key: str, value: str) -> None | CheckError:
        for char in value:
            if char not in self._valid_chars:
                return {
                    'key': key,
                    'error': "str: only chars"
                }