import json
learners = [
    {"id": "L01", "name": "Ada", "minutes": 30},
    {"id": "L02", "name": "Ade", "minutes": 40},
    {"id": "L03", "name": "Musa", "minutes": 20},
]

with open("learners.json", "w") as file:
    json.dump(learners, file, indent=4)

with open("learners.json", "r") as file:
    print(json.load(file))

#### Knowledge check ####
# Why is JSON useful for a small project?
# For data persistence json python has built-in support for json with zero setup 
# unlike complex system like mysql, it's human readable which make it ideal for small script

# How is a JSON file different from a live Python variable?
# json file is a serialized object - a static text - saved on disc while python 
# variable contains python data structure like int, list, dictionary etc that live in RAM

#### Completion Evidence ####
# A valid JSON file and a short explanation of the record fields.
# After running day50_module9.py a json file was created with the name learners.json.
# It contains session records of 3 learners: Ada, Ade and Musa with the following fields:
# id (str):      A unique identifier eg L01
# name (str):    The name of the learner
# minutes (int): Study duration completed in minutes