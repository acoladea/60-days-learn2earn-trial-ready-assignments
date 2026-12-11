course = ('Math', 'M001') #This is a record - an immutable pairs
goals = ["learning python"] #This is a dynamic list - more goals can be added

course[0] = "React" #Output: TypeError: 'tuple' object does not support item assignment
goals.append("Practice react") #Outcome: Item added successfully as list support adding item