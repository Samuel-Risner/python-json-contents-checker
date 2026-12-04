from __future__ import annotations
from typing import TYPE_CHECKING, Any

from .actionStartInterface import ActionStartInterface
from ..actions.str.min_len import ActionStrMinLen
from ..actions.str.max_len import ActionStrMaxLen
from ..actions.str.only_chars import ActionStrOnlyChars
from ..actions.str.no_char import ActionStrNoChars

if TYPE_CHECKING:
    from ..check_error import CheckError
    from ..checker import Checker
    from ..key_inspector import KeyInspector
    from ..actions.str.action_str_interface import ActionStrInterface


class ActionStartAsStr(ActionStartInterface):

    def __init__(self, checker: Checker, err_msg: None|str) -> None:
        self._actions: list[ActionStrInterface] = []
        self._checker = checker
        self._err_msg = err_msg

    def min_len(self, l: int, err_msg: None|str=None):
        self._actions.append(ActionStrMinLen(l, err_msg))
        return self

    def max_len(self, l: int, err_msg: None|str=None):
        self._actions.append(ActionStrMaxLen(l, err_msg))
        return self

    def only_chars(self, valid_chars: str, err_msg: None|str=None):
        self._actions.append(ActionStrOnlyChars(valid_chars, err_msg))
        return self

    def no_chars(self, invalid_chars: str, err_msg:None|str=None):
        self._actions.append(ActionStrNoChars(invalid_chars, err_msg))
        return self

    def next_key(self, key: str, err_msg: None|str=None) -> KeyInspector:
        return self._checker._next_key(key, err_msg) # pyright: ignore[reportPrivateUsage]

    def finish(self) -> Checker:
        return self._checker

    def _check(self, key: str, value: Any, output_dict: dict[str, str | int]) -> None | CheckError:
        if not isinstance(value, str): return {
            'key': key,
            'error': self._err_msg
        }

        for action in self._actions:
            if (res := action.execute(key, value)) is not None: return res

        output_dict[key] = value