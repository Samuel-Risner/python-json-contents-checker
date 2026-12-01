from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ...check_error import CheckError


class ActionIntInterface(ABC):

    @abstractmethod
    def execute(self, key: str, value: int) -> None | CheckError:
        pass