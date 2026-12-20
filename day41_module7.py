"""
It validate learner ID, reject id that includes space or empty
"""

sample_ids = ["L01", "L02", "L03", "L04"]

def validate_learner_ID(learner_ID: str) -> bool:
    if len(learner_ID) == 0 or any([char.isspace() for char in learner_ID]): # Check for invalid Character
        return False
    if not learner_ID.lower() in [item.lower() for item in sample_ids]: # Check id for existence
        return False
    return True

print(validate_learner_ID(""))
print(validate_learner_ID("A"))
print(validate_learner_ID(" "))
print(validate_learner_ID(" L34"))
print(validate_learner_ID("L3 4"))

#####  TEST TABLE ######
#+++++++++++++++++++++++
# Suggestion  |  Prediction | Actual Result
# ("")        |  False      | False
# ("A")       |  False      | False
# (" ")       |  False      | False
# (" L34")   |  False      | False
# ("L3 4")    |  False      | False