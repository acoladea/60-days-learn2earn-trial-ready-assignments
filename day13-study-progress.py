target = 60

def check_progress(study_minutes):
    if study_minutes <= 0:
        study_progress = "Not Started"
    elif study_minutes >= target:
        study_progress = "Completed"
    else:
        study_progress = "In Progress"
    print(study_progress)


#######Testing##########
check_progress(0)  #Prediction : Not Started
check_progress(80) #Prediction : Completed
check_progress(40) #Prediction : In Progress