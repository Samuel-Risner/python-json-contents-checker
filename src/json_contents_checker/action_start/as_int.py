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

    def __init__(self, checker: Checker, err_msg: None|str) -> None:
        self._actions: list[ActionIntInterface] = []
        self._checker = checker
        self._err_msg = err_msg

    def greater_equal(self, ge: int, err_msg: None|str=None):
        self._actions.append(ActionIntGreaterEqual(ge, err_msg))
        return self

    def greater(self, g: int, err_msg: None|str=None):
        self._actions.append(ActionIntGreater(g, err_msg))
        return self

    def lesser_equal(self, le: int, err_msg: None|str=None):
        self._actions.append(ActionIntLesserEqual(le, err_msg))
        return self

    def lesser(self, l: int, err_msg: None|str=None):
            self._actions.append(ActionIntLesser(l, err_msg))
            return self

    def next_key(self, key: str, err_msg: None|str) -> KeyInspector:
        return self._checker._next_key(key, err_msg) # pyright: ignore[reportPrivateUsage]

    def finish(self) -> Checker:
        return self._checker

    def _check(self, key: str, value: Any, output_dict: dict[str, str | int]) -> None | CheckError:
        if not isinstance(value, int): return {
            'key': key,
            'error': self._err_msg
        }

        for action in self._actions:
            if (res := action.execute(key, value)) is not None: return res

        output_dict[key] = value