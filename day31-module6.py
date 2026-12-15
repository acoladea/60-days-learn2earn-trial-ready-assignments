""" 
It calculate the total of session minutes while ignoring
negative number (Invalid input).
"""

def calculate_total(session_minutes: list[int]) -> int:
    total = 0
    for minutes in session_minutes:
        if minutes < 0:
            continue
        total += minutes
    return total

print(calculate_total([]))   
print(calculate_total([-2]))
print(calculate_total([10, 40, - 30]))
print(calculate_total([10]))
print(calculate_total([10, 20, 40]))



##################### Test Cases ##################
#++++++++++++++++++++++++++++++++++++++++++++++++++
# Input             |  Expected Result   |  Output
# ([])              |  0                 |  0
# ([-2])            |  0                 |  0
# ([10, 40, - 30])  |  50 (10 + 40)      |  50
# ([10])            |  10                |  10
# ([10, 20, 40])    |  70 (10 + 20 + 40) |  70  