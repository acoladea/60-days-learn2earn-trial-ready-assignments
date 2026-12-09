topics = ["Python", "Javascript", "Math", "Physics", "Biology"]

####Add Topic#######
topics.append("React")

#####Remove Topic######
topics.remove("Biology")

#####Loop And Display######
for topic in topics:
    print(topic)  #Prediction: Python, Javascript, Math, Physics, React

#####Fail case: Out Range Indexing#####
topics[10] #Prediction: IndexError: list index out of range. There are 5 items with index from 0 to 4