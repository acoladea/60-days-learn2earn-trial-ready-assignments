import json

FILENAME = 'study_data.json'

def load_data():
    try:
        with open(FILENAME, 'r', encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as err:
        print(f"Error: {FILENAME} contains invalid JSON (line {err.lineno}). File left untouched")
        raise
            

def save_data(entry):
    try:
        record = load_data()
    except json.JSONDecodeError:
        print("Aborting save to protect existing data")
        return
    
    record.append(entry)
    with open(FILENAME, 'w', encoding="utf-8") as file:
        json.dump(record, file, indent=4)

if __name__ == '__main__':
    save_data({"subject": "Python", "minutes": 20})
    save_data({"subject": "React", "minutes": 15})
    #print(load_data())

### Knowledge check ###
# Why should these two errors be handled differently?
# These are two distinct errors. The 'FileNotFoundError' could reasonably mean no existing records and start empty.
# The 'json.JSONDecodeError' signal corrupt file and may require stopping safely
#
# How can you demonstrate that damaged data was preserved?
# By not overwriting the corrupted file and stopping safely eg printing message to inform the user of the error
