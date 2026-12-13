def read_passengers():
    while True:
        raw_input = input("Enter the number of passengers (a whole positive number): ")
        try:
            passengers = int(raw_input)
    
            if passengers < 0:
                print("Passenger can't be less than zero")
                continue
            return passengers
        except ValueError:
            print(f"{raw_input} is not a valid input")
            continue
    

def calculate_total(fare, passengers):
    fare_total = passengers * fare
    return fare_total

def show_receipt(fare_total):
    print(f"Total cost is {fare_total}")


###### Testing modular function ######
passengers = read_passengers()
fare_total = calculate_total(500, passengers) # Output: 2000 (500 * 4)
show_receipt(fare_total)             # Output: Total cost is 2000

