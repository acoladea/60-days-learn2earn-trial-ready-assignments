data = 'python, math, , engineering, tuple , Python'
data_list = list(dict.fromkeys([topic.strip().lower() for topic in data.split(',') if topic.strip()]))
print(data_list) # ['python', 'math', 'engineering', 'tuple']
