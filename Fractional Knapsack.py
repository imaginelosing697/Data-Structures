# Function to calculate the maximum profit using Fractional Knapsack
def fractional_knapsack(parcels, capacity):

    # Check whether parcels are available and capacity is positive
    if not parcels or capacity <= 0:
        return 0, []

    # Calculate profit-to-weight ratio for each parcel
    # Sort parcels in descending order of this ratio
    parcels = sorted(parcels, key=lambda x: x['profit'] / x['weight'], reverse=True)

    # Variable to store the total profit
    total_profit = 0

    # List to store the selected parcels
    selected = []

    # Traverse parcels in descending order of profit-to-weight ratio
    for parcel in parcels:

        # Stop if the truck has no remaining capacity
        if capacity == 0:
            break

        # Check whether the entire parcel can fit in the truck
        if parcel['weight'] <= capacity:

            # Take the complete parcel
            selected.append({
                'id': parcel['id'],
                'weight_taken': parcel['weight'],
                'profit': parcel['profit']
            })

            # Add the parcel's full profit
            total_profit += parcel['profit']

            # Reduce the remaining truck capacity
            capacity -= parcel['weight']

        else:
            # Calculate the fraction of the parcel that can fit
            fraction = capacity / parcel['weight']

            # Calculate profit according to the fraction taken
            profit = parcel['profit'] * fraction

            # Store the partially selected parcel
            selected.append({
                'id': parcel['id'],
                'weight_taken': capacity,
                'profit': round(profit, 2)
            })

            # Add the fractional profit to the total profit
            total_profit += profit

            # Truck capacity becomes zero
            capacity = 0

    # Return total profit rounded to 2 decimal places and selected parcels
    return round(total_profit, 2), selected


# Function to display all available parcels
def display_parcels(parcels):

    # Check whether the parcel list is empty
    if not parcels:
        print("No parcels available.")
        return

    print("\n--- Parcel List ---")

    # Display ID, weight, and profit of each parcel
    for p in parcels:
        print(f"ID: {p['id']}, Weight: {p['weight']}kg, Profit: ₹{p['profit']}")


# Main function to control the shipping optimization system
def main():

    # Create an empty list to store parcels
    parcels = []

    # Initialize truck capacity as None (not yet set)
    capacity = None

    # Display the menu repeatedly until the user exits
    while True:
        print("\n--- Shipping Optimization Menu ---")
        print("1. Add Parcel")
        print("2. Set Truck Capacity")
        print("3. View All Parcels")
        print("4. Compute Maximum Profit (Fractional Knapsack)")
        print("5. Exit")

        # Accept the user's menu choice
        choice = input("Enter your choice (1-5): ")

        # Option 1: Add a new parcel
        if choice == '1':

            # Accept parcel ID and remove extra spaces
            pid = input("Enter Parcel ID: ").strip()

            try:
                # Accept parcel weight and profit as floating-point values
                weight = float(input("Enter Weight (kg): "))
                profit = float(input("Enter Profit (₹): "))

                # Ensure weight and profit are positive
                if weight <= 0 or profit <= 0:
                    print("Weight and profit must be positive.")
                    continue

                # Store parcel details in a dictionary inside the list
                parcels.append({'id': pid, 'weight': weight, 'profit': profit})

                print("Parcel added.")

            # Handle invalid numeric input
            except ValueError:
                print("Invalid input. Please enter numeric values for weight and profit.")

        # Option 2: Set the truck's maximum capacity
        elif choice == '2':

            try:
                # Accept truck capacity
                cap = float(input("Enter Truck Capacity (kg): "))

                # Ensure capacity is positive
                if cap <= 0:
                    print("Capacity must be positive.")
                    continue

                # Store the entered capacity
                capacity = cap

                print(f"Truck capacity set to {capacity} kg.")

            # Handle invalid capacity input
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

        # Option 3: Display all available parcels
        elif choice == '3':
            display_parcels(parcels)

        # Option 4: Calculate maximum profit using Fractional Knapsack
        elif choice == '4':

            # Check whether truck capacity has been set
            if capacity is None:
                print("Please set the truck capacity first.")

            # Check whether any parcels are available
            elif not parcels:
                print("No parcels to consider.")

            else:
                # Call the Fractional Knapsack function
                # Store the returned maximum profit and selected parcels
                profit, selected = fractional_knapsack(parcels, capacity)

                # Display the maximum profit
                print(f"\n✅ Maximum Profit: ₹{profit}")

                print("Parcels selected (including partials):")

                # Display details of each selected parcel
                for s in selected:
                    print(f"  - Parcel {s['id']} | Taken: {s['weight_taken']} kg | Profit: ₹{s['profit']}")

        # Option 5: Exit the program
        elif choice == '5':
            print("Exiting program.")
            break

        # Handle invalid menu choices
        else:
            print("Invalid choice. Please try again.")


# Check whether the program is executed directly
if __name__ == "__main__":

    # Start program execution
    main()
