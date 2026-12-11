# Function to maintain the Max Heap property for a subtree
# rooted at index i
def heapify(arr, n, i):

    """
    Maintains the max-heap property for a subtree rooted at index i.
    """

    largest = i             # Assume the root is the largest element

    # Calculate the index of the left child
    left = 2 * i + 1

    # Calculate the index of the right child
    right = 2 * i + 2

    # Check whether the left child is within the array
    # and greater than the current largest element
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Check whether the right child is within the array
    # and greater than the current largest element
    if right < n and arr[right] > arr[largest]:
        largest = right

    # If the largest element is not the root,
    # swap the root with the largest child
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]

        # Recursively heapify the affected subtree
        # to maintain the Max Heap property
        heapify(arr, n, largest)


# Function to sort the array using Heap Sort
def heap_sort(arr):

    """
    Heap Sort algorithm (in-place).
    """

    # Find the total number of elements in the array
    n = len(arr)

    # ---------------- BUILD MAX HEAP ----------------

    # Start from the last non-leaf node and move upwards
    # to convert the array into a Max Heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # ---------------- EXTRACT ELEMENTS ----------------

    # Move the largest element (root) to the end of the array
    # Reduce the heap size after every extraction
    for i in range(n - 1, 0, -1):

        # Swap the root (largest element) with the last
        # element of the current heap
        arr[0], arr[i] = arr[i], arr[0]  # Swap

        # Restore the Max Heap property for the remaining elements
        # The heap size is reduced to i
        heapify(arr, i, 0)


# --------------------------
# USER INPUT & EXECUTION
# --------------------------

# Main function controls the execution of the program
def main():

    # Handle invalid inputs using exception handling
    try:

        # Accept the number of elements from the user
        size = int(input("Enter the number of elements in the array: "))

        # Check whether the entered size is positive
        if size <= 0:
            print("Size must be a positive integer.")
            return

        # Create an empty array to store the elements
        arr = []

        # Accept the specified number of integers from the user
        print(f"Enter {size} integers:")

        for _ in range(size):
            num = int(input())
            arr.append(num)

        # Display the original unsorted array
        print("\nOriginal array:")
        print(arr)

        # Call the Heap Sort function to sort the array
        heap_sort(arr)

        # Display the sorted array in ascending order
        print("\nSorted array (ascending):")
        print(arr)

    # Handle cases where the user enters non-integer values
    except ValueError:
        print("Invalid input! Please enter integers only.")


# Execute the main function only when this file is run directly
if __name__ == "__main__":
    main()
