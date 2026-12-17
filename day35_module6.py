subjects = ["Python", "ai", "Ai", "python", "React", "Javascript", "Math", "math", "aI", "English"]

def count_subjects(subjects: list[str]) -> dict[str, int]:
    entries: dict[str, int] = {}
    for subject in subjects:
        key = subject.lower()
        entries[key] = entries.get(key, 0) + 1
    return entries

subject_counts = count_subjects(subjects)
assert subject_counts["python"] == 2, "python should return 2 occurrence"

####### My Approach ###############
# Step 1: create a dict to hold unique subjects and their counter
# Step 2: loop the subjects
# Step 3: check if subject has been encountered before if No record it first occurrence else increment it occurrence
# Step 4: return the counts