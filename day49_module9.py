with open("goals.txt", 'w') as file:
    file.write("Learn python\n")
    file.write("Do laundry\n")
    file.write("Visit parks\n")

with open("goals.txt", "r") as file:
    for line in file:
        print(line.strip())


#### Knowledge check ####
# What remains after the program exits?
# a persistent file named goal.txt that contain the written data
# When might write mode accidentally erase data?
# When you open the file in a 'w' write mode and already have data in the file. If you don't want to 
# overwrite data you have to open the file in append mode 'a'