######### Old Version #############
sm = [20, 15, 40]
t = sum(sm)
print(f"Total session minutes is: {t}")

###### Refactor Version For Readability#########
"""
Calculate and prints the total duration work/study session in minutes
"""
session_minutes = [20, 15, 40]

def calculate_total(minutes_list: list[int]) -> int:
    return sum(minutes_list)

total = calculate_total(session_minutes)
print(f"Total session minutes is: {total}")