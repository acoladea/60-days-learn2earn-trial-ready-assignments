sessions = []

options = ["ADD", "LIST", "TOTAL", "EXIT"]

def take_command():
    return input(f"Enter command from options ({', '.join(options)}): ").strip().upper()

def process_command():
    
    while True:
        command = take_command()
        if command not in options:
            print("Invalid Command!")
            continue
        if command == "EXIT":
            print("Exiting the program....")
            break
        elif command == "ADD":
                while True:
                    try:
                        minutes = int(input("Enter session in minutes: "))
                        if minutes <= 0:
                            print("Minutes can't be less than or equal to zero")
                            continue
                        sessions.append(minutes)
                        print("Session minute added successfully")
                        break
                    except ValueError:
                        print("Invalid session_minutes value ")
                        continue
        elif command == "LIST":
            if len(sessions) == 0: #Empty Session
                print("Nothing to show. Add at least one session minutes")
                continue
            print(f"Sessions are: ({', '.join([str(session) for session in sessions])})")
            continue
        elif command == "TOTAL":
            total = sum(sessions)
            print(f"Total session minutes is {total}")

process_command()

#####Command Log Result#######
# Command   |  Log Result
# LIST      |  Nothing to show. Add at least one session minutes
# ADD 20    |  Session minute added successfully
# ADD 40    |  Session minute added successfully
# LIST      |  Sessions are: (20, 40)
# TOTAL     |  Total session minutes is 60
# DELETE    |  Invalid Command!
# EXIT      |  Exiting the program....