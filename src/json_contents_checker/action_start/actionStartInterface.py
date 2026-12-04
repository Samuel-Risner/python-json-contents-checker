from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from ..check_error import CheckError
    from ..checker import Checker
    from ..key_inspector import KeyInspector


class ActionStartInterface(ABC):

    @abstractmethod
    def __init__(self, checker: Checker) -> None:
        pass

    @abstractmethod
    def next_key(self, key: str, err_msg: None|str) -> KeyInspector:
        pass

    @abstractmethod
    def _check(self, key: str, value: Any, output_dict: dict[str, str | int]) -> None | CheckError:
        pass