learner_1 = {"id": "01", "name": "Ada", "minutes": 75}
learner_2 = {"id": "02", "name": "Bisi", "minutes": 60}

######Normal Cases#################
learner_1_name = learner_1["name"]
learner_2_reading_target = learner_2["minutes"]

print(learner_1_name)            #Output: Ada
print(learner_2_reading_target)  #Output: 60


########Missing Key Cases(Safe Reading)#############
learner_1_education = learner_1.get("education", "Not Specified")
learner_2_location = learner_2.get("location")
print(learner_1_education)     #Output: Not Specified
print(learner_2_location)      #Output: None