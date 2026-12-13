def duration_entry():
    while True:
        raw_input = input("Enter a study duration in minutes: ")
        try:
            minutes = int(raw_input)
            if minutes < 0:
                raise ValueError
            print("Good job!")
            print(f"You entered a valid minutes: {minutes}")
            print("Exiting the program...")
            break
        except ValueError:
            print(f"It looks like there's a typo, you entered '{raw_input}'")
            continue

duration_entry()