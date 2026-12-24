names = []
def add_name(name: str) -> None:
    names.append(name)

#### Improvement Plan As A Solo #####
# step 1: Improve the function to reject blank white-space and None value
# step 2: document the changes
# step 3: Test the changes with edge cases eg add_name(' ') and add_name(None)
# step 4: Work on the feedback from the test

#### Knowledge Check ####
# Why agree on a data format first?
# It prevent integration mismatches and allow individual interface to be tested with mock data without teammates waiting on each other
# What should happen if a teammate is temporarily unavailable?
# I will document my progress clearly and leaving a clear notes or make a pull request to review
# when they return depending if am implementing or testing feature

### Review Note ####
#calling add_name(' ') add blanks, white space  to the record
#calling add_name(None) succeeded despite the annotation

#### Evidence of Correction ####
def add_name(name: str) -> None:
    if not isinstance(name, str) or name.strip() == "":
        raise ValueError("Enter a valid name")
    names.append(name.strip())