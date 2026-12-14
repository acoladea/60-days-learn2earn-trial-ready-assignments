target = 60
def learner_progress(learner_id, total_minutes):
    if not learner_id or not learner_id.strip():
        print("learner_id argument is required")
        return
    
    try:
        study_minutes = int(total_minutes)
        if study_minutes < 0:
             raise ValueError
    except (ValueError, TypeError):
         print(f"Invalid total_minutes argument - '{total_minutes}'. Expected 0 or positive whole number")
         return
         
    if study_minutes == 0:
        study_progress = "Not Started"
    elif study_minutes >= target:
        study_progress = "Completed"
    else:
        study_progress = "In Progress"
    print(study_progress)
    
        
######### Cases Testing ############
#+++++++++++++++++++++++++++++++++++
#########Fail Cases ####### 
learner_progress(" ", "20")       # learner_id argument is required
learner_progress("U001", "hello") # Invalid total_minutes argument - 'hello'. Expected 0 or positive whole number
learner_progress("U001", "-5")    # Invalid total_minutes argument - '-5'. Expected 0 or positive whole number

###### Normal Cases ########
learner_progress("U001", "0")    # Not Started
learner_progress("U001", "10")   # In Progress
learner_progress("U001", "60")   # Completed