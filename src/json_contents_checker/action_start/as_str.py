from __future__ import annotations
from typing import TYPE_CHECKING, Any

from .actionStartInterface import ActionStartInterface
from ..actions.str.min_len import ActionStrMinLen
from ..actions.str.max_len import ActionStrMaxLen

if TYPE_CHECKING:
    from ..check_error import CheckError
    from ..checker import Checker
    from ..key_inspector import KeyInspector
    from ..actions.str.action_str_interface import ActionStrInterface


class ActionStartAsStr(ActionStartInterface):

    def __init__(self, checker: Checker) -> None:
        self._actions: list[ActionStrInterface] = []
        self._checker = checker

    def min_len(self, l: int):
        self._actions.append(ActionStrMinLen(l))
        return self

    def max_len(self, l: int):
        self._actions.append(ActionStrMaxLen(l))
        return self

    def next_key(self, key: str) -> KeyInspector:
        return self._checker._next_key(key) # pyright: ignore[reportPrivateUsage]

    def finish(self) -> Checker:
        return self._checker

    def _check(self, key: str, value: Any) -> None | CheckError:
        if not isinstance(value, str): return {
            'key': key,
            'error': "str: not of type str"
        }

        for action in self._actions:
            res = action.execute(key, value)

            if res is not None: return res