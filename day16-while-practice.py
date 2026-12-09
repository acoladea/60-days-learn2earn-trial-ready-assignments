choices = ["Play", "Pause", "Exit"]

while True:
    choice = input(f"Enter your choice ({', '.join(choices)}): ").strip().capitalize()

    if choice == "Exit":
        print("Exiting the loop...")
        break
    if choice not in choices:
        print("Your choice is invalid!")
        print(f"Valid choices are ({', '.join(choices)})")
        continue
    print(f"Your current choice is {choice}")
