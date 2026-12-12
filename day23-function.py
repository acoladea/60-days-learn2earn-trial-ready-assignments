def calculate_total(minutes_list: list) -> int:
    return sum(minutes_list)

def reached_target(minutes, target) -> bool:
    return minutes >= target

total = calculate_total([20, 10, 30])
has_reached_target = reached_target(total, 60)

print(total)              #Expected output: 60
print(has_reached_target) #Expected output: True