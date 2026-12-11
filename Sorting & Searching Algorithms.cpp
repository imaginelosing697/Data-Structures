#include <iostream>  // For input and output operations (cin, cout)
#include <cstdlib>   // For dynamic memory allocation (malloc, realloc, free)
#include <cstring>   // For string comparison using strcmp
using namespace std;


// Structure to store student details
struct Student {
    int roll;        // Stores student roll number
    char name[50];   // Stores student name
    float cgpa;      // Stores student CGPA
};


// ---------- SEARCH FUNCTIONS ----------

// Linear Search: Search for a student using roll number
int linearSearch(Student* students, int count, int id) {

    // Traverse through all student records one by one
    for (int i = 0; i < count; i++) {

        // Check whether the current student's roll number matches the given ID
        if (students[i].roll == id)
            return i;  // Return the index if the student is found
    }

    // Return -1 if the student is not found
    return -1;
}


// Binary Search: Search for a student using roll number
// Requires student records to be sorted by roll number
int binarySearch(Student* students, int count, int id) {

    // Initialize the search range
    int low = 0, high = count - 1;

    // Continue searching while the range is valid
    while (low <= high) {

        // Calculate the middle index
        int mid = (low + high) / 2;

        // Check whether the middle student's roll number matches the ID
        if (students[mid].roll == id)
            return mid;

        // If the required ID is greater, search the right half
        else if (students[mid].roll < id)
            low = mid + 1;

        // If the required ID is smaller, search the left half
        else
            high = mid - 1;
    }

    // Return -1 if the student is not found
    return -1;
}


// ---------- SORTING FUNCTIONS ----------

// Bubble Sort: Arrange students alphabetically by name
void bubbleSortByName(Student* students, int count) {

    // Outer loop controls the number of passes
    for (int i = 0; i < count - 1; i++) {

        // Compare adjacent student names in each pass
        for (int j = 0; j < count - i - 1; j++) {

            // strcmp compares two names alphabetically
            // If result is greater than 0, the names are in the wrong order
            if (strcmp(students[j].name, students[j + 1].name) > 0) {

                // Swap the two student records
                swap(students[j], students[j + 1]);
            }
        }
    }
}


// Selection Sort: Arrange students according to CGPA
// ascending = true means ascending order
// ascending = false means descending order
void selectionSortByCGPA(Student* students, int count, bool ascending = true) {

    // Traverse the array to select the correct element for each position
    for (int i = 0; i < count - 1; i++) {

        // Assume the current position contains the required element
        int idx = i;

        // Find the smallest or largest CGPA in the remaining array
        for (int j = i + 1; j < count; j++) {

            // Check for ascending order
            if (ascending) {

                // Find the student with the smallest CGPA
                if (students[j].cgpa < students[idx].cgpa)
                    idx = j;

            } else {

                // Find the student with the largest CGPA
                if (students[j].cgpa > students[idx].cgpa)
                    idx = j;
            }
        }

        // Place the selected student at the correct position
        swap(students[i], students[idx]);
    }
}


// ---------- DISPLAY FUNCTION ----------

// Function to display all student records
void displayStudents(Student* students, int count) {

    // Check whether there are any student records
    if (count == 0) {
        cout << "No student data available.\n";
        return;
    }

    cout << "\n--- Student Records ---\n";

    // Traverse and display each student's details
    for (int i = 0; i < count; i++) {

        cout << "\nStudent " << i + 1 << ":\n";

        // Display roll number
        cout << "Roll Number: " << students[i].roll << endl;

        // Display student name
        cout << "Name: " << students[i].name << endl;

        // Display student CGPA
        cout << "CGPA: " << students[i].cgpa << endl;
    }

    cout << "--------------------------\n";
}


// ---------- MAIN ----------

int main() {

    // Initialize a pointer to store student records dynamically
    Student* students = nullptr;

    // Initially, there are no student records
    int count = 0;

    // Variable to store the user's menu choice
    int choice;

    // Display the menu repeatedly until the user chooses Exit
    do {
        cout << "\nMenu:\n";
        cout << "1. Add One Student\n";
        cout << "2. Display All Students\n";
        cout << "3. Linear Search by Roll\n";
        cout << "4. Binary Search by Roll (sorted)\n";
        cout << "5. Sort by Name (Bubble Sort)\n";
        cout << "6. Sort by CGPA Ascending (Selection Sort)\n";
        cout << "7. Sort by CGPA Descending (Selection Sort)\n";
        cout << "8. Exit\n";

        // Accept the user's choice
        cout << "Enter your choice: ";
        cin >> choice;

        // Execute the selected menu operation
        switch(choice) {

            // Case 1: Add a new student
            case 1: {

                // Increase allocated memory to store one additional student
                students = (Student*) realloc(students, (count + 1) * sizeof(Student));

                // Check whether memory allocation was successful
                if (students == nullptr) {
                    cout << "Memory allocation failed.\n";
                    exit(1);
                }

                // Accept student roll number
                cout << "Enter Roll Number: ";
                cin >> students[count].roll;

                // Clear the newline character left in the input buffer
                cin.ignore();

                // Accept the student's full name
                cout << "Enter Name: ";
                cin.getline(students[count].name, 50);

                // Accept student CGPA
                cout << "Enter CGPA: ";
                cin >> students[count].cgpa;

                // Increase the total student count
                count++;

                cout << "\n Student added successfully!\n";

                // Display all student records after adding
                displayStudents(students, count);

                break;
            }

            // Case 2: Display all student records
            case 2:

                // Call the display function
                displayStudents(students, count);

                break;


            // Case 3: Search using Linear Search
            case 3: {

                // Variable to store the roll number to search
                int id;

                cout << "Enter Roll Number to search (Linear): ";
                cin >> id;

                // Call Linear Search and store the returned index
                int idx = linearSearch(students, count, id);

                // Check whether the student was found
                if (idx != -1) {

                    cout << "\n Student Found:\n";

                    // Display the found student's details
                    cout << "Roll: " << students[idx].roll
                         << ", Name: " << students[idx].name
                         << ", CGPA: " << students[idx].cgpa << endl;

                } else {

                    // Display message if the student is not found
                    cout << " Student not found.\n";
                }

                break;
            }


            // Case 4: Search using Binary Search
            case 4: {

                // Variable to store the roll number to search
                int id;

                cout << "Enter Roll Number to search (Binary): ";
                cin >> id;

                // Sort student records by roll number before binary search
                // Binary Search requires sorted data
                for (int i = 0; i < count - 1; i++) {

                    // Compare adjacent roll numbers
                    for (int j = 0; j < count - i - 1; j++) {

                        // Swap records if they are in the wrong order
                        if (students[j].roll > students[j + 1].roll)
                            swap(students[j], students[j + 1]);
                    }
                }

                // Call Binary Search and store the returned index
                int idx = binarySearch(students, count, id);

                // Check whether the student was found
                if (idx != -1) {

                    cout << "\n Student Found:\n";

                    // Display the found student's details
                    cout << "Roll: " << students[idx].roll
                         << ", Name: " << students[idx].name
                         << ", CGPA: " << students[idx].cgpa << endl;

                } else {

                    // Display message if the student is not found
                    cout << " Student not found.\n";
                }

                // Display the current student list sorted by roll number
                cout << "\n Current Sorted List by Roll (for verification):\n";
                displayStudents(students, count);

                break;
            }


            // Case 5: Sort students alphabetically using Bubble Sort
            case 5:

                // Call Bubble Sort function
                bubbleSortByName(students, count);

                cout << "\n Students sorted by Name (Alphabetical).\n";

                // Display sorted student records
                displayStudents(students, count);

                break;


            // Case 6: Sort students by CGPA in ascending order
            case 6:

                // Pass true to sort CGPA from lowest to highest
                selectionSortByCGPA(students, count, true);

                cout << "\n Students sorted by CGPA (Ascending).\n";

                // Display sorted student records
                displayStudents(students, count);

                break;


            // Case 7: Sort students by CGPA in descending order
            case 7:

                // Pass false to sort CGPA from highest to lowest
                selectionSortByCGPA(students, count, false);

                cout << "\n Students sorted by CGPA (Descending).\n";

                // Display sorted student records
                displayStudents(students, count);

                break;


            // Case 8: Exit the program
            case 8:

                cout << "Exiting program.\n";

                break;


            // Handle invalid menu choices
            default:

                cout << "Invalid choice!\n";
        }

    } while(choice != 8);  // Repeat until the user enters 8

    // Release dynamically allocated memory
    free(students);

    // Return 0 to indicate successful program execution
    return 0;
}
