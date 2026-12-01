from __future__ import annotations
from typing import TYPE_CHECKING

from src.action_start.dud import ActionStartDud
from src.action_start.as_str import ActionStartAsStr, ActionStartInterface

if TYPE_CHECKING:
    from src.checker import CheckError, CheckTypesInterface, Checker


class KeyInspector():

    def __init__(self, key: str, checker: Checker) -> None:
        self._key = key
        self._checker = checker
        checker._add_key_inspector(self) # pyright: ignore[reportPrivateUsage]
        self._action_start: ActionStartInterface = ActionStartDud(checker)

    def as_str(self) -> ActionStartAsStr:
        self._action_start = ActionStartAsStr(self._checker)
        return self._action_start

    def _check(self, check_type: CheckTypesInterface) -> None | CheckError:
        value = check_type.get_value(self._key)

        if value is None: return {
            'error': "missing value",
            "key": self._key
        }

        return self._action_start._check(self._key, value) # pyright: ignore[reportPrivateUsage]