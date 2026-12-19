"""
Counting Valid Session by ignoring zero and negative values
"""


def buggy_count_valid_session(session_minutes: list[int]) -> int:
    num_of_valid_session = 0
    for minute in session_minutes:
        if minute > -1:
            num_of_valid_session += 1
    return num_of_valid_session


def fixed_count_valid_session(session_minutes: list[int]) -> int:
    num_of_valid_session = 0
    for minute in session_minutes:
        if minute > 0:
            num_of_valid_session += 1
    return num_of_valid_session


### Bug Report Before Fix ##########
print(buggy_count_valid_session([30, 35, 15, 18])) # Expected: 4, Got: 4
print(buggy_count_valid_session([20, 0, 15, 18]))  # Expected: 3, Got: 4
print(buggy_count_valid_session([30, -45, 0, 18])) # Expected: 2, Got: 3

### Report After Bug Fix #########
print(fixed_count_valid_session([30, 35, 15, 18])) # Expected: 4, Got: 4
print(fixed_count_valid_session([20, 0, 15, 18]))  # Expected: 3, Got: 3
print(fixed_count_valid_session([30, -45, 0, 18])) # Expected: 2, Got: 2
