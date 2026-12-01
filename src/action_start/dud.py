from __future__ import annotations
from typing import TYPE_CHECKING, Any

from src.action_start.actionStartInterface import ActionStartInterface

if TYPE_CHECKING:
    from src.check_error import CheckError
    from src.checker import Checker
    from src.key_inspector import KeyInspector


class ActionStartDud(ActionStartInterface):

    def __init__(self, checker: Checker) -> None:
        self._checker = checker

    def next_key(self, key: str) -> KeyInspector:
        return self._checker._next_key(key) # pyright: ignore[reportPrivateUsage]

    def finish(self) -> Checker:
        return self._checker

    def _check(self, key: str, value: Any) -> None | CheckError:
        return {
            'key': key,
            "error": "no check set"
        }