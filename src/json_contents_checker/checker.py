from __future__ import annotations
from typing import TYPE_CHECKING

from .key_inspector import KeyInspector

if TYPE_CHECKING:
    from .check_error import CheckError
    from .check_types.flask_args import CheckTypesInterface


class Checker():

    def __init__(self) -> None:
        self._key_inspectors: list[KeyInspector] = []

    def inspect_key(self, key: str, err_msg: None|str=None) -> KeyInspector:
        return KeyInspector(key, self, err_msg)

    def _next_key(self, key: str, err_msg: None|str) -> KeyInspector:
        return KeyInspector(key, self, err_msg)

    def _add_key_inspector(self, key_inspector: KeyInspector) -> None:
        self._key_inspectors.append(key_inspector)

    def check(self, check_type: CheckTypesInterface, output_dict: dict[str, str | int] = dict()) -> None | CheckError:
        for key_inspector in self._key_inspectors:
            res = key_inspector._check(check_type, output_dict) # pyright: ignore[reportPrivateUsage]

            if res is not None: return res