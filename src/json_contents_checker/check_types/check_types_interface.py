from abc import ABC, abstractmethod
from typing import Any


class CheckTypesInterface(ABC):

    @abstractmethod
    def get_value(self, key: str) -> None | Any:
        pass