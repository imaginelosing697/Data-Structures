def merge_sort(arr):
    """
    Merge Sort Algorithm to sort delivery times in ascending order.
    """
    # Continue dividing the array until each part has one element
    if len(arr) > 1:

        # Find the middle index of the array
        mid = len(arr) // 2

        # Divide the array into left and right halves
        left_half = arr[:mid]
        right_half = arr[mid:]

        # Recursively sort both halves
        merge_sort(left_half)
        merge_sort(right_half)

        # Initialize pointers for left half, right half, and main array
        i = j = k = 0

        # Merge the two sorted halves into the original array
        while i < len(left_half) and j < len(right_half):

            # Compare delivery times of both halves
            if left_half[i]['delivery_time'] <= right_half[j]['delivery_time']:

                # Copy the smaller delivery time into the original array
                arr[k] = left_half[i]
                i += 1  # Move to the next element in the left half

            else:
                # Copy the smaller delivery time from the right half
                arr[k] = right_half[j]
                j += 1  # Move to the next element in the right half

            k += 1  # Move to the next position in the original array

        # Copy any remaining elements from the left half
        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        # Copy any remaining elements from the right half
        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1


# Function to display all online delivery orders
def display_orders(orders):

    # Check whether the order list is empty
    if not orders:
        print("No orders to display.")
        return

    print("\n--- Online Orders ---")

    # Display each order with its serial number, ID, and delivery time
    for i, order in enumerate(orders, 1):
        print(f"{i}. Order ID: {order['id']}, Delivery Time: {order['delivery_time']} minutes")


# Main function to control the online delivery system
def main():

    # Create an empty list to store delivery orders
    orders = []

    # Keep displaying the menu until the user chooses to exit
    while True:
        print("\n--- Online Delivery System Menu ---")
        print("1. Add Order")
        print("2. Display Orders")
        print("3. Sort Orders by Delivery Time (Merge Sort)")
        print("4. Exit")

        # Accept the user's menu choice
        choice = input("Enter your choice (1-4): ")

        # Option 1: Add a new delivery order
        if choice == '1':

            # Accept the order ID and remove extra spaces
            order_id = input("Enter Order ID: ").strip()

            try:
                # Accept delivery time as an integer
                delivery_time = int(input("Enter Delivery Time (in minutes): "))

                # Store order ID and delivery time as a dictionary
                orders.append({'id': order_id, 'delivery_time': delivery_time})

                print("Order added successfully.")

            # Handle invalid input if delivery time is not an integer
            except ValueError:
                print("Invalid delivery time. Please enter an integer.")

        # Option 2: Display all stored orders
        elif choice == '2':
            display_orders(orders)

        # Option 3: Sort orders using Merge Sort
        elif choice == '3':

            # Check whether there are any orders to sort
            if not orders:
                print("No orders to sort.")
            else:
                # Sort orders according to delivery time
                merge_sort(orders)
                print("Orders sorted by delivery time successfully.")

        # Option 4: Exit the program
        elif choice == '4':
            print("Exiting program.")
            break

        # Handle invalid menu choices
        else:
            print("Invalid choice. Please try again.")


# Check whether the program is being executed directly
if __name__ == "__main__":
    # Start the main function
    main()
