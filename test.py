from typing import Any

from src.json_contents_checker import CheckError, Checker # , CheckerChain


def _output_test_res(name: str, res: None | CheckError, data: Any, expected_none: bool) -> int:
    successful_test = 0

    if (expected_none and res is None) or (not expected_none and res is not None):
        successful_test = 1
        print("✅", end="")
    else:
        print("❌", end="")

    print(f"  {name}")
    print(f"        DATA:  {data}")
    print(f"         RES:  {res}")
    print()

    return successful_test



def check_missing_value() -> tuple[int, int]:
    successful_tests = 0

    data: dict[str, str] = {"a": "something"}

    res0 = Checker().inspect_key("b").as_str().finish().check_flask_args(data)
    res1 = Checker().inspect_key("a").as_str().finish().check_flask_args(data)

    successful_tests += _output_test_res("missing value - 0", res0, data, False)
    successful_tests += _output_test_res("missing value - 1", res1, data, True)

    return (2, successful_tests)



def check_str_len() -> tuple[int, int]:
    successful_tests = 0

    data: dict[str, str] = {"a": "something"}

    res0 = Checker().inspect_key("a").as_str().min_len(4).finish().check_flask_args(data)
    res1 = Checker().inspect_key("a").as_str().min_len(40).finish().check_flask_args(data)

    res2 = Checker().inspect_key("a").as_str().max_len(4).finish().check_flask_args(data)
    res3 = Checker().inspect_key("a").as_str().max_len(40).finish().check_flask_args(data)

    successful_tests += _output_test_res("str len - 0", res0, data, True)
    successful_tests += _output_test_res("str len - 1", res1, data, False)
    successful_tests += _output_test_res("str len - 2", res2, data, False)
    successful_tests += _output_test_res("str len - 3", res3, data, True)

    return (4, successful_tests)

def check_str_only_chars() -> tuple[int, int]:
    successful_tests = 0

    data: dict[str, str] = {"a": "something"}

    res0 = Checker().inspect_key("a").as_str().only_chars("something").finish().check_flask_args(data)
    res1 = Checker().inspect_key("a").as_str().only_chars("z").finish().check_flask_args(data)
    res2 = Checker().inspect_key("a").as_str().only_chars("s").finish().check_flask_args(data)

    successful_tests += _output_test_res("str only chars - 0", res0, data, True)
    successful_tests += _output_test_res("str only chars - 1", res1, data, False)
    successful_tests += _output_test_res("str only chars - 2", res2, data, False)

    return (3, successful_tests)

def check_str_no_chars() -> tuple[int, int]:
    successful_tests = 0

    data: dict[str, str] = {"a": "something"}

    res0 = Checker().inspect_key("a").as_str().no_chars("something").finish().check_flask_args(data)
    res1 = Checker().inspect_key("a").as_str().no_chars("z").finish().check_flask_args(data)
    res2 = Checker().inspect_key("a").as_str().no_chars("s").finish().check_flask_args(data)
    res3 = Checker().inspect_key("a").as_str().no_chars("abcs").finish().check_flask_args(data)

    successful_tests += _output_test_res("str no chars - 0", res0, data, False)
    successful_tests += _output_test_res("str no chars - 1", res1, data, True)
    successful_tests += _output_test_res("str no chars - 2", res2, data, False)
    successful_tests += _output_test_res("str no chars - 3", res3, data, False)

    return (4, successful_tests)



def check_int_greater_equal() -> tuple[int, int]:
    successful_tests = 0

    data: dict[str, int] = {"a": 10}

    res0 = Checker().inspect_key("a").as_int().greater_equal(10).finish().check_json_parsed(data)
    res1 = Checker().inspect_key("a").as_int().greater_equal(11).finish().check_json_parsed(data)
    res2 = Checker().inspect_key("a").as_int().greater_equal(9).finish().check_json_parsed(data)

    successful_tests += _output_test_res("int greater equal - 0", res0, data, True)
    successful_tests += _output_test_res("int greater equal - 1", res1, data, False)
    successful_tests += _output_test_res("int greater equal - 2", res2, data, True)

    return (3, successful_tests)

def check_int_greater() -> tuple[int, int]:
    successful_tests = 0

    data: dict[str, int] = {"a": 10}

    res0 = Checker().inspect_key("a").as_int().greater(10).finish().check_json_parsed(data)
    res1 = Checker().inspect_key("a").as_int().greater(11).finish().check_json_parsed(data)
    res2 = Checker().inspect_key("a").as_int().greater(9).finish().check_json_parsed(data)

    successful_tests += _output_test_res("int greater - 0", res0, data, False)
    successful_tests += _output_test_res("int greater - 1", res1, data, False)
    successful_tests += _output_test_res("int greater - 2", res2, data, True)

    return (3, successful_tests)

def check_int_lesser_equal() -> tuple[int, int]:
    successful_tests = 0

    data: dict[str, int] = {"a": 10}

    res0 = Checker().inspect_key("a").as_int().lesser_equal(10).finish().check_json_parsed(data)
    res1 = Checker().inspect_key("a").as_int().lesser_equal(11).finish().check_json_parsed(data)
    res2 = Checker().inspect_key("a").as_int().lesser_equal(9).finish().check_json_parsed(data)

    successful_tests += _output_test_res("int lesser equal - 0", res0, data, True)
    successful_tests += _output_test_res("int lesser equal - 1", res1, data, True)
    successful_tests += _output_test_res("int lesser equal - 2", res2, data, False)

    return (3, successful_tests)

def check_int_lesser() -> tuple[int, int]:
    successful_tests = 0

    data: dict[str, int] = {"a": 10}

    res0 = Checker().inspect_key("a").as_int().lesser(10).finish().check_json_parsed(data)
    res1 = Checker().inspect_key("a").as_int().lesser(11).finish().check_json_parsed(data)
    res2 = Checker().inspect_key("a").as_int().lesser(9).finish().check_json_parsed(data)

    successful_tests += _output_test_res("int lesser - 0", res0, data, False)
    successful_tests += _output_test_res("int lesser - 1", res1, data, True)
    successful_tests += _output_test_res("int lesser - 2", res2, data, False)

    return (3, successful_tests)



if __name__ == "__main__":
    tests = [
        check_missing_value,

        check_str_len,
        check_str_only_chars,
        check_str_no_chars,

        check_int_greater_equal,
        check_int_greater,
        check_int_lesser_equal,
        check_int_lesser,
    ]

    amount_tests = 0
    successful_tests = 0

    for test in tests:
        res = test()
        amount_tests += res[0]
        successful_tests += res[1]

    print(f"Amount tests: {amount_tests} -> ✅ {successful_tests} ❌ {amount_tests-successful_tests}")



def inspect_email():
    data: dict[str, str] = {"email": "test_foo@test.com"}

    print(Checker().inspect_key("email").as_email().finish().check_flask_args(data))



# checker = (Checker()
#     .inspect_key("username", "Username was not supplied")
#         .as_str("Username is not a string")
#         .min_len(4, "Username is too short (min len: {constraint})")
#         .max_len(32, "Username is to long")
#         .only_chars("abcdefghijklmnopqrstuvwxyz", "Username contains invalid characters")
#         # the username has to be at least 4 chars long, but not more than 32
#         # and may only consist of the letters a-z

#     .next_key("email")
#         .as_str()
#         .max_len(128)
#         .min_len(4)

#     .next_key("password")
#         .as_str()
#         .max_len(256)
#         .min_len(12)

#     .finish()
# )

# result = checker.check_flask_args({"username": "foo"})

# if result is None:
#     print("all args OK")
# else:
#     print("Error:")
#     print(result)



# check_username = (Checker()
#     .inspect_key("username")
#         .as_str()
#         .min_len(4)
#         .max_len(16)
#     .finish()
# )

# check_password = (Checker()
#     .inspect_key("password")
#         .as_str()
#         .min_len(12)
#         .max_len(128)
#     .finish()
# )

# check_email = (Checker()
#     .inspect_key("email")
#         .as_email()
#     .finish()
# )

# chain = CheckerChain([check_username, check_password, check_email])

# data = {
#     "username": "x",
#     "password": "123"
# }
# res = chain.check_all_flask_args(data)

# print(res)