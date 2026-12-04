from __future__ import annotations
from typing import TYPE_CHECKING, Any
from email_validator import validate_email, EmailNotValidError

from .actionStartInterface import ActionStartInterface

if TYPE_CHECKING:
    from ..check_error import CheckError
    from ..checker import Checker
    from ..key_inspector import KeyInspector
    from ..actions.str.action_str_interface import ActionStrInterface


class ActionStartAsEmail(ActionStartInterface):

    def __init__(self, checker: Checker, err_msg: None|str, err_msg_override: None|str) -> None:
        self._actions: list[ActionStrInterface] = []
        self._checker = checker
        self._err_msg = err_msg
        self._err_msg_override = err_msg_override

    def next_key(self, key: str, err_msg: None|str=None) -> KeyInspector:
        return self._checker._next_key(key, err_msg) # pyright: ignore[reportPrivateUsage]

    def finish(self) -> Checker:
        return self._checker

    def _check(self, key: str, value: Any, output_dict: dict[str, str | int]) -> None | CheckError:
        if not isinstance(value, str): return {
            'key': key,
            'error': self._err_msg
        }

        try:

            # Check that the email address is valid. Turn on check_deliverability
            # for first-time validations like on account creation pages (but not
            # login pages).
            email_info = validate_email(
                value,
                check_deliverability=False,
                allow_quoted_local=False,
            )

        except EmailNotValidError as e:
            return {
                'key': key,
                'error': str(e) if self._err_msg_override is None else self._err_msg_override
            }

        for action in self._actions:
            if (res := action.execute(key, value)) is not None: return res

        output_dict[key] = email_info.normalized