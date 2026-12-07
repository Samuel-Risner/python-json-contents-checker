from __future__ import annotations
from typing import TYPE_CHECKING, Any

from .actionStartInterface import ActionStartInterface

if TYPE_CHECKING:
    from check_error import CheckError
    from checker import Checker
    from key_inspector import KeyInspector


class ActionStartDud(ActionStartInterface):

    def __init__(self, checker: Checker) -> None:
        self._checker = checker

    def next_key(self, key: str, err_msg: None|str) -> KeyInspector:
        return self._checker._next_key(key, err_msg) # pyright: ignore[reportPrivateUsage]

    def finish(self) -> Checker:
        return self._checker

    def _check(self, key: str, value: Any, output_dict: dict[Any, Any]) -> None | CheckError:
        return {
            'key': key,
            "error": "no check set"
        }