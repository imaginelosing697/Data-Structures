#include <iostream>   // For input and output operations
#include <string.h>   // For string functions like strlen()
#include <math.h>     // For mathematical operations like pow()
#include <algorithm>  // For reverse() function
#define SIZE 50       // Define maximum size of expression as 50
using namespace std;


// ================= Stack Implementation Using Singly Linked List =================

// Structure representing one node of the stack
struct Node {
    int data;       // Stores the data of the node
    Node* next;     // Pointer to the next node
};

// Global pointer pointing to the top element of the stack
Node* topNode = NULL;


// PUSH: Insert an element onto the stack
void push(int x) {

    // Dynamically create a new node
    Node* newNode = new Node();

    // Store the given value in the new node
    newNode->data = x;

    // Connect the new node to the current top node
    newNode->next = topNode;

    // Update topNode to point to the new node
    topNode = newNode;
}


// POP: Remove and return the top element from the stack
int pop() {

    // Check whether the stack is empty
    if (topNode == NULL) {
        cout << "Stack Underflow!\n";
        return -1;
    }

    // Store the current top node temporarily
    Node* temp = topNode;

    // Store the data of the top node
    int val = temp->data;

    // Move topNode to the next node
    topNode = topNode->next;

    // Delete the removed node to free memory
    delete temp;

    // Return the removed element
    return val;
}


// EMPTY: Check whether the stack is empty
bool empty() {

    // Return true if topNode is NULL
    return (topNode == NULL);
}


// PEEK: Return the top element without removing it
int peek() {

    // Return -1 if the stack is empty
    if (topNode == NULL) return -1;

    // Return the data of the top node
    return topNode->data;
}


// ================= Utility Functions =================


// Function to check whether a character is an operator
bool isOperator(char c) {

    // Check for arithmetic operators
    return (c == '+' || c == '-' || c == '*' || c == '/' || c == '^');
}


// Function to determine the precedence of an operator
int precedence(char ch) {

    // Highest precedence for exponentiation
    if (ch == '^')
        return 3;

    // Medium precedence for multiplication and division
    else if (ch == '*' || ch == '/')
        return 2;

    // Lowest precedence for addition and subtraction
    else if (ch == '+' || ch == '-')
        return 1;

    // Return -1 if the character is not an operator
    else
        return -1;
}


// ================= Infix → Postfix =================


// Function to convert an infix expression into postfix expression
void conversionPostfix(char infix[], char postfix[]) {

    // i is used to traverse the infix expression
    // j is used to insert characters into the postfix expression
    int i, j = 0;

    // Traverse the infix expression character by character
    for (i = 0; infix[i] != '\0'; i++) {

        // If the character is an operand (alphabet), add it to postfix
        if (isalpha(infix[i])) {
            postfix[j++] = infix[i];
        }

        // If opening bracket is found, push it onto the stack
        else if (infix[i] == '(') {
            push(infix[i]);
        }

        // If closing bracket is found
        else if (infix[i] == ')') {

            // Pop operators until an opening bracket is found
            while (!empty() && peek() != '(') {
                postfix[j++] = pop();
            }

            // Remove the opening bracket from the stack
            pop();
        }

        // If an operator is found
        else if (isOperator(infix[i])) {

            // Pop operators having greater or equal precedence
            while (!empty() && precedence(infix[i]) <= precedence(peek())) {
                postfix[j++] = pop();
            }

            // Push the current operator onto the stack
            push(infix[i]);
        }
    }

    // Pop all remaining operators from the stack
    while (!empty()) {
        postfix[j++] = pop();
    }

    // Add null character to mark the end of the postfix expression
    postfix[j] = '\0';

    // Display the converted postfix expression
    cout << "\nPostfix Expression is: " << postfix << endl;
}


// ================= Infix → Prefix =================


// Function to convert an infix expression into prefix expression
void conversionPrefix(char infix[], char prefix[]) {

    // Find the length of the infix expression
    int len = strlen(infix);

    // Reverse the infix expression
    reverse(infix, infix + len);

    // Interchange opening and closing brackets after reversing
    for (int i = 0; i < len; i++) {

        // Replace opening bracket with closing bracket
        if (infix[i] == '(') infix[i] = ')';

        // Replace closing bracket with opening bracket
        else if (infix[i] == ')') infix[i] = '(';
    }

    // Initialize index for the prefix expression
    int j = 0;

    // Traverse the reversed infix expression
    for (int i = 0; i < len; i++) {

        // If an operand is found, add it to prefix
        if (isalpha(infix[i])) {
            prefix[j++] = infix[i];
        }

        // If opening bracket is found, push it onto the stack
        else if (infix[i] == '(') {
            push(infix[i]);
        }

        // If closing bracket is found
        else if (infix[i] == ')') {

            // Pop operators until an opening bracket is found
            while (!empty() && peek() != '(') {
                prefix[j++] = pop();
            }

            // Remove the opening bracket
            pop();
        }

        // If an operator is found
        else if (isOperator(infix[i])) {

            // Pop operators having greater or equal precedence
            while (!empty() && precedence(infix[i]) <= precedence(peek())) {
                prefix[j++] = pop();
            }

            // Push the current operator onto the stack
            push(infix[i]);
        }
    }

    // Pop all remaining operators from the stack
    while (!empty()) {
        prefix[j++] = pop();
    }

    // Add null character to mark the end of the expression
    prefix[j] = '\0';

    // Reverse the result to obtain the final prefix expression
    reverse(prefix, prefix + j);

    // Display the converted prefix expression
    cout << "\nPrefix Expression is: " << prefix << endl;
}


// ================= Postfix Evaluation =================


// Function to evaluate a postfix expression using a stack
void evaluationPostfix(char postfix[]) {

    // Variables for final answer, operands, and user input
    int ans, op1, op2, n;

    // Traverse the postfix expression from left to right
    for (int i = 0; postfix[i] != '\0'; i++) {

        // If an operand is found
        if (isalpha(postfix[i])) {

            // Ask the user to enter its numerical value
            cout << "\nEnter value for " << postfix[i] << ": ";
            cin >> n;

            // Push the entered value onto the stack
            push(n);
        }

        // If an operator is found
        else if (isOperator(postfix[i])) {

            // Pop the second operand
            op2 = pop();

            // Pop the first operand
            op1 = pop();

            // Perform the operation according to the operator
            switch (postfix[i]) {

                case '+': ans = op1 + op2; break;  // Addition

                case '-': ans = op1 - op2; break;  // Subtraction

                case '*': ans = op1 * op2; break;  // Multiplication

                case '/': ans = op1 / op2; break;  // Division

                case '^': ans = int(pow(op1, op2)); break;  // Exponentiation
            }

            // Push the calculated result back onto the stack
            push(ans);
        }
    }

    // Pop the final result from the stack
    ans = pop();

    // Display the evaluated answer
    cout << "\nAnswer of the expression is: " << ans << endl;
}


// ================= Prefix Evaluation =================


// Function to evaluate a prefix expression using a stack
void evaluationPrefix(char prefix[]) {

    // Variables for final answer, operands, and user input
    int ans, op1, op2, n;

    // Find the length of the prefix expression
    int len = strlen(prefix);

    // Traverse the prefix expression from right to left
    for (int i = len - 1; i >= 0; i--) {

        // If an operand is found
        if (isalpha(prefix[i])) {

            // Ask the user to enter its numerical value
            cout << "\nEnter value for " << prefix[i] << ": ";
            cin >> n;

            // Push the entered value onto the stack
            push(n);
        }

        // If an operator is found
        else if (isOperator(prefix[i])) {

            // Pop the first operand
            op1 = pop();

            // Pop the second operand
            op2 = pop();

            // Perform the operation according to the operator
            switch (prefix[i]) {

                case '+': ans = op1 + op2; break;  // Addition

                case '-': ans = op1 - op2; break;  // Subtraction

                case '*': ans = op1 * op2; break;  // Multiplication

                case '/': ans = op1 / op2; break;  // Division

                case '^': ans = int(pow(op1, op2)); break;  // Exponentiation
            }

            // Push the calculated result back onto the stack
            push(ans);
        }
    }

    // Pop the final result from the stack
    ans = pop();

    // Display the evaluated answer
    cout << "\nAnswer of the prefix expression is: " << ans << endl;
}


// ================= Main Function =================

int main() {

    // Variable to store the menu choice
    int ch;

    // Character arrays to store expressions
    char postfix[SIZE], prefix[SIZE], infix[SIZE], res;

    // Accept the infix expression from the user
    cout << "Enter the infix expression: ";
    cin >> infix;

    // Display the menu repeatedly until the user exits
    do {

        cout << "\n1: Conversion to Postfix\n2: Evaluation of Postfix\n";
        cout << "3: Conversion to Prefix\n4: Evaluation of Prefix\n";

        // Accept the user's choice
        cout << "Enter your choice: ";
        cin >> ch;

        // Perform the selected operation
        switch (ch) {

            // Case 1: Convert infix expression to postfix
            case 1:
                conversionPostfix(infix, postfix);
                break;

            // Case 2: Evaluate the postfix expression
            case 2:
                evaluationPostfix(postfix);
                break;

            // Case 3: Convert infix expression to prefix
            case 3:
                conversionPrefix(infix, prefix);
                break;

            // Case 4: Evaluate the prefix expression
            case 4:
                evaluationPrefix(prefix);
                break;

            // Handle invalid menu choices
            default:
                cout << "Invalid choice" << endl;
        }

        // Ask whether the user wants to continue
        cout << "Do you want to continue (y/n): ";
        cin >> res;

    } while (res == 'y' || res == 'Y');

    // End the program successfully
    return 0;
}
