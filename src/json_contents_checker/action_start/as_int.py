from __future__ import annotations
from typing import TYPE_CHECKING, Any

from .actionStartInterface import ActionStartInterface

if TYPE_CHECKING:
    from ..check_error import CheckError
    from ..checker import Checker
    from ..key_inspector import KeyInspector
    from ..actions.int.action_int_interface import ActionIntInterface


class ActionStartAsInt(ActionStartInterface):

    def __init__(self, checker: Checker) -> None:
        self._actions: list[ActionIntInterface] = []
        self._checker = checker

    def next_key(self, key: str) -> KeyInspector:
        return self._checker._next_key(key) # pyright: ignore[reportPrivateUsage]

    def finish(self) -> Checker:
        return self._checker

    def _check(self, key: str, value: Any) -> None | CheckError:
        if not isinstance(value, int): return {
            'key': key,
            'error': "int: not of type int"
        }

        for action in self._actions:
            res = action.execute(key, value)

            if res is not None: return res