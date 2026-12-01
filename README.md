# Python JSON Contents Checker

Python library that makes checking user arguments easy

# Concept

This library provides a declarative approach to input validation. Instead of manually checking individual values, types, and other constraints, these requirements for the input are instead defined in a `Checker` instance.

Each key can be assigned a set of validation rules, such as an expected data type, minimum and maximum length or size or valid characters. These rules collectively describe what a valid input should look like.

The library then compares the provided data against these definitions and reports whether the contents meet the specified requirements.

This approach helps to keep input validation consistent and readable.

# How to use

## Installation

```sh
pip install json-contents-checker
```

## Import

```py
from json_contents_checker import Checker, CheckTypeFlaskArgs
```

## Example code

```py
checker = Checker() \
    .inspect_key("username") \
        .as_str() \
        .min_len(4) \
        .max_len(32) \
    .next_key("email") \
        .as_str() \
        .max_len(128) \
        .min_len(4) \
    .next_key("password") \
        .as_str() \
        .max_len(256) \
        .min_len(12) \
    .finish()

result = checker.check(CheckTypeFlaskArgs({}))

if result is None:
    print("all args OK")
else:
    print(f"Error:\n\tKey: {result['key']}\n\tMsg: {result['error']}")
```

## Result

If all the checks were successful `None` is returned, otherwise an object with the keys `key` and `error` is returned.
 - `key`: the key where the error occurred
 - `error` short error message

# Versions

## `0.0.X`

All the versions starting with `0.0.` are test versions

# License

This project is licensed under the AGPL-3.0 license.

You can find a copy of the license [here](https://github.com/Samuel-Risner/python-json-contents-checker/blob/main/LICENSE)