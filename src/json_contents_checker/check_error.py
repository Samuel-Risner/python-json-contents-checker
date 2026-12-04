from typing import TypedDict


class CheckError(TypedDict):
    key: str
    error: None | str