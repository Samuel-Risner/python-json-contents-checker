from typing import Literal, TypeAlias, TypedDict


T_error_msg: TypeAlias = \
    Literal["missing value"] | \
    Literal["no check set"] | \
    Literal["str: not a str"] | Literal["str: min_len"] | Literal["str: max_len"]

class CheckError(TypedDict):
    key: str
    error: T_error_msg