fare = 500

def calculate_fare(passengers):
    if passengers <= 0:
        print("Passengers count must be positive")
        return

    fare_total = passengers * fare
    print(f"Total cost is {fare_total}")

calculate_fare(0)  #Output: Passengers count must be positive
calculate_fare(4)  #Output: Total cost is 2000 (500 * 4)
calculate_fare(-3) #Output: Passengers count must be positive