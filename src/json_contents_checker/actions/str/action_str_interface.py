from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionStrInterface(ABC):

    @abstractmethod
    def execute(self, key: str, value: str) -> None | CheckError:
        pass