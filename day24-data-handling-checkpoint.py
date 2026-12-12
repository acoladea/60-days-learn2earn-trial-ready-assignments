learners_record = {
    "ada":    [20, 40, 10],
    "bosun":  [10, 0, 15],
    "rahman": [23, 44, 12]
}

def calculate_total(minute_list: list[int]) -> int:
    return sum(minute_list)



def print_report(records: dict[str, list[int]]) -> None:
    for key, minutes in records.items():
        total = calculate_total(minutes)
        print(f"{key.capitalize()} Total: {total}")


###### Printing Report And The Output #######
print_report(learners_record)
# Ada Total: 70
# Bosun Total: 25
# Rahman Total: 79

###### Data Model Explanation #######
# learners_record are stored in dictionary data model with learner's name as key and 
# their respective list of session minutes as values for easy lookup