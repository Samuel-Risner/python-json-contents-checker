# Python JSON Contents Checker

Python library that makes checking user arguments easy

# Concept

This library provides a declarative approach to input validation. Instead of manually checking individual values, types, and other constraints, these requirements for the input are instead defined in a `Checker` instance.

Each key can be assigned a set of validation rules, such as an expected data type, minimum and maximum length or size or valid characters. These rules collectively describe what a valid input should look like.

The library then compares the provided data against these definitions and reports whether the contents meet the specified requirements.

This approach helps to keep input validation consistent and readable.

# Docs

## Installation

```sh
pip install json-contents-checker
```

## Import

```py
from json_contents_checker import Checker
```

## How to use

### Create the checker

Start by creating an instance of `Checker`, here all the rules are defined.

The checking (and data passing) will be done at a later point, meaning that the same `Checker` instance and rules can be reused in different places without having to define them multiple times.

Example code:

```py
from json_contents_checker import Checker


checker = (Checker()
    .inspect_key("username")
        .as_str()
        .min_len(4)
        .max_len(32)
    .finish()
)
```

### Run checks

After creating the `Checker` instance, creating the rules and calling `finished` the actual data checks can be done.

There a different check functions, depending on the supplied data:

check function | usage
--- | ---
`check_flask_args` | with Flask request arguments (e.g. posted form data)
`check_json_parsed` | with parsed json data (no prior disinfection or checks need to be done, the data simply needs to be parsed beforehand)

Optionally supply a dictionary that will receive the checked/disinfected data.

Example code:

```py
from json_contents_checker import Checker


checker = Checker() #...

data = {"key": "value"}
disinfected_data = dict() # optional

result = checker.check_json_parsed(
    data,
    disinfected_data
)

# or:

result = checker.check_json_parsed(data)
```

### Result

If all the checks were successful `None` is returned, otherwise an object with the keys `key` and `error` is returned.
 - `key`: the key where the error occurred
 - `error`: `None` or a custom error message (see [here](#custom-error-messages) for more info on custom error messages)

```py
checker = ...
result = checker.check_...(...)

if result is None:
    print("all args OK")
else:
    print("Error:")
    print(result)

    # Error:
    # {
    #     'key': 'key_where_error_occurred',
    #     'error': None
    # }
```

### Custom error messages

Custom error messages are added when creating the `Checker` object.

Example code:

```py
from json_contents_checker import Checker


checker = (Checker()
    .inspect_key("username", "Username was not supplied")
        .as_str("Username is not a string")
        .min_len(4, "Username is too short")
        .max_len(32, "Username is to long")
        .only_chars("abcdefghijklmnopqrstuvwxyz", "Username contains invalid characters")
    .finish()
)
```

When using functions that use constraints (e.g. `min_len`, `max_len` etc.) the constraint can be used in the error message by using `{constraint}`.

Example code:

```py
from json_contents_checker import Checker


checker = (Checker()
    .inspect_key("username", "Username was not supplied")
        .as_str("Username is not a string")
        .min_len(4, "Username is too short (min len: {constraint})")
        .max_len(32, "Username is to long (min len: {constraint})")
        .only_chars("abcdefghijklmnopqrstuvwxyz", "Username contains invalid characters (valid characters: {constraint})")
    .finish()
)
```

### Chaining checks

Chaining sets allows single checks to be created (e.g. for password, username etc.) and then having them combined for larger actions.

This prevents checks for specific keys from being implemented multiple times.

Example code:

```py
from json_contents_checker import Checker, CheckerChain


check_username = (Checker()
    .inspect_key("username")
        .as_str()
        .min_len(4)
        .max_len(16)
    .finish()
)

check_password = (Checker()
    .inspect_key("password")
        .as_str()
        .min_len(12)
        .max_len(128)
    .finish()
)

check_email = (Checker()
    .inspect_key("email")
        .as_email()
    .finish()
)

chain = CheckerChain([check_username, check_password, check_email])

data = { ... }

res = chain.check_all_flask_args(data)
```

## Example code

```py
from json_contents_checker import Checker


checker = (Checker()
    .inspect_key("username")
        .as_str()
        .min_len(4)
        .max_len(32)
        .only_chars("abcdefghijklmnopqrstuvwxyz")
        # the username has to be at least 4 chars long, but not more than 32
        # and may only consist of the letters a-z

    .next_key("email")
        .as_str()
        .max_len(128)
        .min_len(4)

    .next_key("password")
        .as_str()
        .max_len(256)
        .min_len(12)

    .finish()
)

result = checker.check_flask_args({})

if result is None:
    print("all args OK")
else:
    print("Error:")
    print(result)
```

# Comprehensive overview

## Overview for `as_str`

function | explanation
--- | ---
`min_len` | the minimum length the string may have
`max_len` | the maximum length the string may have
`only_chars` | the string may only consist of these chars (`*`)
`no_chars` | the string may not contain these chars (`**`)

> (`*`) Example usage for `only_chars`
>
> ```py
> checker = (Checker()
>     .inspect_key("...")
>         .as_str().
>         .only_chars("abcdef")
>         # ...
> ```
>
> The string may only consist of the letters `abcdef`
>
> Valid strings: `a`, `adcaf`, `aaabbb`
>
> Invalid strings: `j`, `abcx`, `xyz`

> (`**`) Example usage for `no_chars`
>
> ```py
> checker = (Checker()
>     .inspect_key("...")
>         .as_str().
>         .no_chars("xyz")
>         # ...
> ```
>
> The string may not contain the letters `xyz`
>
> Valid strings: `abc`, `def`, `?`, `"-_-!`
>
> Invalid strings: `y`, `abcx`, `xyz`

## Overview for `as_int`

function | explanation
--- | ---
`greater_equal` | the integer needs to be `>=` than the passed value
`greater` | the integer needs to be `>` than the passed value
`lesser_equal` | the integer needs to be `<=` than the passed value
`lesser` | the integer needs to be `<` than the passed value

## Overview for `as_email`

No sub tests are defined.

The email checking is done via the `email-validator` package. (See [Credits](#credits) for more info)

The error message `err_msg` will be used if the value is not a string. If the email check fails a human readable error message by `email-validator` will be returned, unless `err_msg_override` is set, in which case that error message will be returned.

# Versions

## `0.0.X`

All the versions starting with `0.0.` are test versions

## `1.0.0`

Basic implementation

## `1.0.1`

 - added custom error messages
 - added email check
 - moved `CheckTypeFlaskArgs`and `CheckTypeJsonArgs` into `check_...` functions
 - added chained checks

## `1.0.2`

 - improved typing

# Links

[GitHub](https://github.com/Samuel-Risner/python-json-contents-checker)

[PyPI](https://pypi.org/project/json-contents-checker/)

# Credits

The email checking functionality uses the module `email-validator` by Joshua Tauberer and is licensed under the Unlicense. Check out the project on the [PyPI website](https://pypi.org/project/email-validator/).

# License

This project is licensed under the AGPL-3.0 license.

You can find a copy of the license [here](https://github.com/Samuel-Risner/python-json-contents-checker/blob/main/LICENSE)