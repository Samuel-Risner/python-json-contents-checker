from __future__ import annotations
from typing import TYPE_CHECKING, Any

from ..actions.int.greater_equal import ActionIntGreaterEqual
from ..actions.int.greater import ActionIntGreater
from ..actions.int.lesser_equal import ActionIntLesserEqual
from ..actions.int.lesser import ActionIntLesser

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

    def greater_equal(self, ge: int):
        self._actions.append(ActionIntGreaterEqual(ge))
        return self

    def greater(self, g: int):
        self._actions.append(ActionIntGreater(g))
        return self

    def lesser_equal(self, le: int):
        self._actions.append(ActionIntLesserEqual(le))
        return self

    def lesser(self, l: int):
            self._actions.append(ActionIntLesser(l))
            return self

    def next_key(self, key: str) -> KeyInspector:
        return self._checker._next_key(key) # pyright: ignore[reportPrivateUsage]

    def finish(self) -> Checker:
        return self._checker

    def _check(self, key: str, value: Any, output_dict: dict[str, str | int]) -> None | CheckError:
        if not isinstance(value, int): return {
            'key': key,
            'error': "int: not of type int"
        }

        for action in self._actions:
            if (res := action.execute(key, value)) is not None: return res

        output_dict[key] = value