###### Simulation Of Error And Correction ######
minutes = [20, 10, 40]
# Fail Case
int("five") # ValueError: invalid literal for int() with base 10: 'five'
# Correction
int('10') # Passing valid base 10 integer to int()

# Fail Case
minutes[3]    # IndexError: list index out of range
# Correction
minutes[0]    # Passing index value that is within range

# Fail Case
sum(30)     # TypeError: 'int' object is not iterable
# Correction
sum(minutes) # sum() expected iterable e.g a list and minutes is a list



