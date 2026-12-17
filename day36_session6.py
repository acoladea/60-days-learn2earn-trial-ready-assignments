def get_total_minutes(session_minutes: list[int]) -> int:
    total = 0
    for minutes in session_minutes:
        if minutes <= 0: continue
        total += minutes
    return total

def get_valid_sessions(session_minutes: list[int]) -> list[int]:
    valid_sessions = []
    for minutes in session_minutes:
        if minutes <= 0: continue # invalid minute is ignored eg. zero or negative value
        valid_sessions.append(minutes)
    return valid_sessions

def get_longest_session(session_minutes: list[int]) -> int:
    longest = 0
    for minutes in session_minutes:
        if minutes > longest:
            longest = minutes
    return longest

def session_report(session_minutes: list[int]):
    total_minutes = get_total_minutes(session_minutes)
    valid_sessions = get_valid_sessions(session_minutes)
    longest_session = get_longest_session(session_minutes)
    number_valid_of_sessions = len(valid_sessions)

    print(f"Total session minutes is: {total_minutes}")
    if number_valid_of_sessions == 0:
        print("No valid session")
    else:
        print(f"There {'is' if number_valid_of_sessions == 1 else 'are'} {number_valid_of_sessions} valid session: [{', '.join([str(session) for session in valid_sessions])}]")
    if number_valid_of_sessions == 0:
        print("sessions is empty or no valid session, hence, there no longest session")
    else:
        print(f"The longest session is: {longest_session}")
    return {
        "total_minutes": total_minutes,
        "valid_sessions": valid_sessions,
        "longest_session": longest_session
    }

assert session_report([20, -4, 15]) == {"total_minutes": 35, "valid_sessions": [20, 15], "longest_session": 20}, "Unexpected result"
print()
assert session_report([])           == {"total_minutes": 0, "valid_sessions": [], "longest_session": 0}, "Unexpected result"
print()
assert session_report([20, 5, 15])  == {"total_minutes": 40, "valid_sessions": [20, 5, 15], "longest_session": 20}, "Unexpected result"
print()
assert session_report([-4, -15])    == {"total_minutes": 0, "valid_sessions": [], "longest_session": 0}, "Unexpected result"
print()
assert session_report([0, -4, 15])  == {"total_minutes": 15, "valid_sessions": [15], "longest_session": 15}, "Unexpected result"
