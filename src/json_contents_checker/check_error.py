from typing import Literal, TypeAlias, TypedDict


T_error_msg: TypeAlias = \
    Literal["missing value"] | \
    Literal["no check set"] | \
    Literal["str: not of type str"] | Literal["str: min len"] | Literal["str: max len"] | Literal["str: only chars"] | Literal["str: no char"] | \
    Literal["int: not of type int"] | Literal["int: greater equal"] | Literal["int: greater"] | Literal["int: lesser equal"] | Literal["int: lesser"]

class CheckError(TypedDict):
    key: str
    error: T_error_msg