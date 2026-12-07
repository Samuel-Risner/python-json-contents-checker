from __future__ import annotations
from typing import TYPE_CHECKING, Any

from .action_start.as_str import ActionStartAsStr
from .action_start.as_int import ActionStartAsInt
from .action_start.as_email import ActionStartAsEmail
from .action_start.dud import ActionStartDud

if TYPE_CHECKING:
    from .checker import Checker
    from .action_start.actionStartInterface import ActionStartInterface
    from .check_types.check_types_interface import CheckTypesInterface
    from .check_error import CheckError


class KeyInspector():

    def __init__(self, key: str, checker: Checker, err_msg: None|str) -> None:
        self._key = key
        self._checker = checker
        checker._add_key_inspector(self) # pyright: ignore[reportPrivateUsage]
        self._action_start: ActionStartInterface = ActionStartDud(checker)
        self._err_msg = err_msg

    def as_str(self, err_msg: None|str=None) -> ActionStartAsStr:
        self._action_start = ActionStartAsStr(self._checker, err_msg)
        return self._action_start

    def as_int(self, err_msg: None|str=None) -> ActionStartAsInt:
        self._action_start = ActionStartAsInt(self._checker, err_msg)
        return self._action_start

    def as_email(self, err_msg: None|str=None, err_msg_override: None|str=None) -> ActionStartAsEmail:
            self._action_start = ActionStartAsEmail(self._checker, err_msg, err_msg_override)
            return self._action_start

    def _check(
            self,
            check_type: CheckTypesInterface,
            output_dict: dict[Any, Any]
        ) -> None | CheckError:
        
        value = check_type.get_value(self._key)

        if value is None: return {
            "key": self._key,
            'error': self._err_msg
        }

        return self._action_start._check(self._key, value, output_dict) # pyright: ignore[reportPrivateUsage]