from datetime import date

KNOWN_LEARNER = {"L001", "L002", "L003"}

def valid_date(record, key) -> bool:
    date_val = record.get(key)
    if not isinstance(date_val, str) or len(date_val) != 10:
        return False
    try:
        date.fromisoformat(record.get(key))
        return True
    except ValueError:
        return False
        

def validate_session(record: dict[str, str | int]) -> tuple[bool, str]:
    learner_id = record.get("learner_id")
    if not isinstance(learner_id, str) or not learner_id.strip():
        return False, "Missing learner_id"
    
    if not record.get("learner_id") in KNOWN_LEARNER:
        return False, f"Unknown learner_id: {learner_id}"

    topic = record.get("topic")
    if not isinstance(topic, str) or not topic.strip():
        return False, "Topic is missing"

    minutes = record.get("minutes")
    if isinstance(minutes, bool) or not isinstance(minutes, int) or minutes < 0:
        return False, "Minutes must be Non-negative integer"
    
    if not valid_date(record, 'date'):
        return False, "Date must be formatted properly: 'YYYY-MM-DD'"
    
    return True, 'Valid Session'

if __name__ == '__main__':
    valid_record = {'learner_id': 'L001', 'topic': 'Python', 'date': '2021-05-04', 'minutes': 70}
    print(validate_session(valid_record)) # Valid Record


    missing_learner_record = {'topic': 'React', 'date': '2021-05-04', 'minutes': 70}
    print(validate_session(missing_learner_record)) # Missing learner record

    negative_minute_record = {'learner_id': 'L001', 'topic': 'Python', 'date': '2021-05-04', 'minutes': -70}
    print(validate_session(negative_minute_record))



##### Knowledge check #####
# Which fields are missing from the bad example?
# Topic and date fields are missing 
#
# Why should validation happen before file writing?
# To avoid corrupting the database due to missing values, badly formatted values etc