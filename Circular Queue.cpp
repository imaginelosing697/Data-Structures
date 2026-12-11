#include<iostream>       // For input and output operations
using namespace std;

// Define the maximum size of the circular queue
const int MAX=5;


// Class to implement Pizza Parlour order management using Circular Queue
class PizzaParlour
{
    int front,rear;      // Pointers to the front and rear of the queue
    int orders[MAX];     // Array to store customer order IDs

    public:

    // Constructor to initialize the queue
    PizzaParlour()
    {
        front=rear=-1;   // -1 indicates that the queue is empty
    }

    // Function declarations
    int addOrder(int data);
    void serveOrder();
    void display();
};


// Function to add a new order into the circular queue
int PizzaParlour::addOrder(int id)
{
    // Check whether the queue is initially empty
    if(rear==-1)
    {
        // Set both front and rear to the first position
        front=rear=0;

        // Insert the order ID at the rear position
        orders[rear]=id;

        return 1;        // Return 1 indicating successful insertion
    }

    else
    {
        // Calculate the next rear position using circular increment
        int pos=(rear+1)%MAX;

        // Check whether the queue is full
        // If next rear position becomes equal to front, queue is full
        if(pos==front)
        {
            cout<<"\nCafe is Full.Please wait.\n";
            return 0;    // Return 0 indicating insertion failure
        }

        else
        {
            // Update rear to the next circular position
            rear=pos;

            // Insert the new order ID
            orders[rear]=id;

            return true; // Return true indicating successful insertion
        }
    }
}


// Function to serve and remove the front order from the queue
void PizzaParlour::serveOrder()
{
    // Check whether the queue is empty
    if(front==-1)
    {
        cout<<"\nDont serve no customer in Cafe.\n";
    }

    else
    {
        // Display the order being served
        cout<<"\n Order No. "<<orders[front]<<" is served.\n";

        // Check whether only one order is present
        if(front==rear)
        {
            // Reset both pointers because the queue becomes empty
            front=rear=-1;
        }

        else
        {
            // Move front to the next position using circular increment
            front=(front+1)%MAX;
        }
    }
}


// Function to display all pending orders in the queue
void PizzaParlour::display()
{
    int i=0;

    // Check whether the queue is empty
    if(front==-1)
    {
        cout<<"\nCafe is Empty.No orders.\n";
        return;
    }

    else
    {
        cout<<"Order Id's:"<<endl;

        // Traverse the queue from front to rear
        // Use modulo to move circularly through the array
        for(i=front;i!=rear;i=((i+1)%MAX))
        {
            // Display the current order ID
            cout<<orders[i]<<"  ";
        }

        // Display the last order at the rear position
        cout<<orders[rear];
    }
}


// Main function
int main()
{
    int ch,id=0;         // ch stores menu choice, id generates order IDs
    char ans;            // Stores user's choice to continue or exit

    // Create an object of PizzaParlour class
    PizzaParlour p;

    // Display menu repeatedly until the user chooses to stop
    do
    {
        cout<<"*****KBT cafe*****"<<endl;
        cout<<"****Menu*****"<<endl;
        cout<<"1.Please give your order\n2.Serve order are\n3.Display orders\n4.Exit\n";

        // Accept the user's menu choice
        cout<<"Enter your choice";
        cin>>ch;

        // Perform the selected operation
        switch(ch)
        {
            // Case 1: Add a new order
            case 1:

                // Generate the next order ID
                id++;

                // Call addOrder() to insert the order into the queue
                if(p.addOrder(id))
                {
                    cout<<"Thank you for order!!!"<<endl;

                    // Display the generated order ID
                    cout<<"Your order id is : "<<id<<endl;
                }

                else
                {
                    // Decrease ID if the order could not be inserted
                    id--;
                }

                break;


            // Case 2: Serve the next order
            case 2:

                // Call serveOrder() to remove the front order
                p.serveOrder();

                break;


            // Case 3: Display all pending orders
            case 3:

                cout<<"The order remaning to serve are"<<endl;

                // Call display() to show all pending orders
                p.display();

                break;


            // Handle invalid menu choices
            default:

                cout<<"Invalid choice"<<endl;
        }

        // Ask the user whether to continue
        cout<<"\nDo you want to continue"<<endl;
        cin>>ans;

    }while(ans=='y'||ans=='Y');  // Continue if user enters y or Y

    // Display exit message
    cout<<"\nThank You.Keep Visiting.";

}
