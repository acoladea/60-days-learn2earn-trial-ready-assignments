"""

"""
names = []
def add_name(name: str) -> None:
    names.append(name)


#### Knowledge Check ####
# What evidence makes feedback useful?
# Focusing on specific behavior and reproducible example e.g (add_name(' ')) and explanation on the impact
# like corrupting the list data

# How can you respond respectfully when you disagree with a reviewer?
# acknowledge their point, explain the reasoning or constraints behind my approach with data
# and ask clarifying questions to aligns on best trade-offs

#### Reviews ######
#calling add_name(' ') add blanks, white space only to the record
#calling add_name(None) succeeded despite the annotation


#### Recommendation ######
# use strip str method to remove unintended string before and after a string value
# None and empty string should be reject has they could be corrupt list data
