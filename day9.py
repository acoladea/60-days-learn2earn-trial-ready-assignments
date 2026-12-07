#########Fictional Study Duration########
study_duration = int(input("Enter your study duration (in minutes): "))
print(study_duration / 60)


########Execution cases########
####Normal Case#######
# When duration minutes is 120 minutes it prints 2.0 hours

#####Error case######
# When 'hello' is passed as minutes it failed with the message - ValueError: invalid literal
# for int() with base 10: 'hello'