def study_session(minutes, topics):
    if minutes <= 0 or topics.strip() == "":
        print("Session is not eligible")
        return
    
    print("Session is eligible")


######Test Cases##############
#Eligible Cases
study_session(10, "Python") #Output: Session is eligible
study_session(40, "Javascript")  #Output: Session is eligible

#InEligible Cases
study_session(30, "    ")                 #Output: Session is not eligible
study_session(-10, "CSS") #Output: Session is not eligible