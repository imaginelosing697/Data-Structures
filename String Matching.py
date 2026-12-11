# Function to find all occurrences of a pattern in the given text
def naive_string_match(text, pattern):

    # Store the length of the text and pattern
    n = len(text)
    m = len(pattern)

    # List to store the starting indices where the pattern is found
    positions = []

    # Check if the pattern is empty
    if m == 0:
        print("Empty pattern! Matches at all positions.")

        # Return all possible positions in the text
        return list(range(n + 1))

    # If pattern is longer than text, matching is not possible
    if m > n:
        return []  # Pattern can't be longer than text

    # Try matching the pattern at every possible position in the text
    for i in range(n - m + 1):

        # Assume the pattern matches initially
        match = True

        # Compare each character of the pattern with the text
        for j in range(m):

            # Check whether the current characters are different
            if text[i + j] != pattern[j]:

                # Mark that the pattern does not match at this position
                match = False

                # Stop comparing characters at this position
                break

        # If all characters matched, store the starting index
        if match:
            positions.append(i)

    # Return the list of all matching positions
    return positions


# Main function to accept input and display the result
def main():

    # Display the algorithm heading
    print("=== Naive String Matching Algorithm ===")

    # Accept the text from the user
    text = input("Enter the text: ")

    # Accept the pattern to search for
    pattern = input("Enter the pattern: ")

    # Call the Naive String Matching function
    result = naive_string_match(text, pattern)

    # Check whether the pattern was found
    if result:

        # Display all starting indices where the pattern occurs
        print(f"\n✅ Pattern found at indices: {result}")

        # Display the matching substring for each index
        for idx in result:
            print(f"  - text[{idx}:{idx+len(pattern)}] = '{text[idx:idx+len(pattern)]}'")

    else:
        # Display a message if no match is found
        print("\n❌ Pattern not found in the text.")


# Check whether the program is executed directly
if __name__ == "__main__":

    # Start program execution
    main()
