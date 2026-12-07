from __future__ import annotations
from typing import TYPE_CHECKING, Any

from .check_types.flask_args import CheckTypeFlaskArgs
from .check_types.json_parsed import CheckTypeJsonParsed

if TYPE_CHECKING:
    from .checker import Checker
    from .check_types.check_types_interface import CheckTypesInterface
    from .check_error import CheckError


class CheckerChain():

    def __init__(self, chain: list[Checker]):
        self._chain = chain

    def add_to_chain(self, checker: Checker):
        self._chain.append(checker)

    def check_all(
            self,
            check_type: CheckTypesInterface,
            output_dict: dict[Any, Any] = dict()
        ) -> None | CheckError:

        for checker in self._chain:
            res = checker.check(check_type, output_dict)

            if res is not None: return res

    def check_all_flask_args(
            self,
            data: dict[str, str],
            output_dict: dict[Any, Any] = dict()
        ) -> None | CheckError:

        return self.check_all(CheckTypeFlaskArgs(data), output_dict)

    def check_all_json_parsed(
            self,
            data: dict[str, str | int] | dict[str, str] | dict[str, int],
            output_dict: dict[Any, Any] = dict()
        ) -> None | CheckError:

        return self.check_all(CheckTypeJsonParsed(data), output_dict)