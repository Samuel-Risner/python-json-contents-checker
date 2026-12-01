from __future__ import annotations
from typing import TYPE_CHECKING

from src.key_inspector import KeyInspector

if TYPE_CHECKING:
    from src.check_error import CheckError
    from src.check_types.flask_args import CheckTypesInterface


class Checker():

    def __init__(self) -> None:
        self._key_inspectors: list[KeyInspector] = []

    def inspect_key(self, key: str) -> KeyInspector:
        return KeyInspector(key, self)

    def _next_key(self, key: str) -> KeyInspector:
        return KeyInspector(key, self)

    def _add_key_inspector(self, key_inspector: KeyInspector) -> None:
        self._key_inspectors.append(key_inspector)

    def check(self, check_type: CheckTypesInterface) -> None | CheckError:
        for key_inspector in self._key_inspectors:
            res = key_inspector._check(check_type) # pyright: ignore[reportPrivateUsage]

            if res is not None: return res

# x = Checker() \
#     .inspect_key("test") \
#         .as_str() \
#             .min_len(5) \
#     .finish()

# y = x.check(CheckTypeFlaskArgs({}))