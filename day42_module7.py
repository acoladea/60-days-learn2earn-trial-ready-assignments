# Question 1
# What will the following code print, and why does it behave that way?
def add_skill(skill, skills_list=[]):
    skills_list.append(skill)
    return skills_list

print(add_skill("Python"))    # Will print: ['Python'] 
print(add_skill("WordPress")) # Will print: ['Python', 'WordPress',]

#### Answer ######
# Mutable argument is passed by reference, so add_skill is appending to the same list object

# Question 2
# What happens if you run scores["L03"] versus scores.get("L03", 0)? When should you choose one over the other?
scores = {"L01": 85, "L02": 92}

##### Answers ##########
# scores["L03"] will raise IndexError and scores.get("L03", 0) will return default value of 0
# key index lookup should be used when you want to throw error for missing key
# get method should be used when application can continue with missing key

# Question 3
# Why does the following code raise a RuntimeError, and how would you rewrite it to 
# safely remove learners with scores below 50?
scores = {"L01": 85, "L02": 40, "L03": 75, "L04": 30}

for learner_id, score in scores.items():
    if score < 50:
        del scores[learner_id]

###### Answers ######
# del scores[learner_id] change the size of scores and that is a runtime error
# correct implementation
for learner_id, score in scores.copy().items(): # A copy is iterated
    if score < 50:
        del scores[learner_id] # score < 50 deleted from the original score


# Question 4
# Write a function count_statuses(records: list[dict]) -> dict that takes a list of dictionaries like:
records = [
    {"id": "L01", "status": "active"},
    {"id": "L02", "status": "inactive"},
    {"id": "L03", "status": "active"}
]
# and returns a dictionary counting how many times each status appears (e.g., {"active": 2, "inactive": 1}).

#### Answer #####
def count_statuses(records: list[dict]) -> dict:
    counter = {}
    for record in records:
        status = record["status"]
        counter[status] = counter.get(status, 0) + 1


# Question 5
# In Python, when does the else block in a for loop execute? Give a short example using a loop 
# searching for a target value in a list or dictionary.

##### Answers #######
# else block is executed after the end of the loop did not hit return or break during execution of iteration block

def find_target(target: int, items: list[int]) -> bool:
    for item in items:
        if item == target:
            return True
    else:
        return False


### Corrections ####
# Missing key does not raise index instead KeyError