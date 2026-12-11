# Import copy module to create a deep copy of the binary search tree
import copy

# Import deque to implement a queue for level-order traversal
from collections import deque


# Node class represents an individual node in the binary search tree
class Node:
    def __init__(self, key):
        self.key = key          # Stores the value of the node
        self.left = None        # Stores reference to the left child
        self.right = None       # Stores reference to the right child


# BST class contains all operations performed on a Binary Search Tree
class BST:
    def __init__(self):
        self.root = None        # Initially, the tree is empty

    # Function to insert a new node into the BST
    def insert(self, key):

        # Recursive function to find the correct position for insertion
        def _insert(root, key):

            # If the current position is empty, create a new node
            if root is None:
                return Node(key)

            # If the value is smaller, insert it into the left subtree
            if key < root.key:
                root.left = _insert(root.left, key)

            # If the value is greater, insert it into the right subtree
            elif key > root.key:
                root.right = _insert(root.right, key)

            # Duplicate values are not allowed in this BST
            else:
                print(f"Duplicate entry '{key}' not inserted.")

            return root

        # Update the root after insertion
        self.root = _insert(self.root, key)

    # Function to delete a node from the BST
    def delete(self, key):

        # Finds the node having the minimum value in a subtree
        def _min_value_node(node):
            current = node

            # The minimum value is always present in the leftmost node
            while current.left:
                current = current.left

            return current

        # Recursive function to locate and delete the required node
        def _delete(root, key):

            # If the tree or subtree is empty, return None
            if not root:
                return root

            # Search for the node in the left subtree
            if key < root.key:
                root.left = _delete(root.left, key)

            # Search for the node in the right subtree
            elif key > root.key:
                root.right = _delete(root.right, key)

            # Node to be deleted has been found
            else:

                # Case 1: Node has no left child
                if not root.left:
                    return root.right

                # Case 2: Node has no right child
                elif not root.right:
                    return root.left

                # Case 3: Node has two children
                # Find the inorder successor (smallest value in right subtree)
                temp = _min_value_node(root.right)

                # Replace the current node's value with the successor's value
                root.key = temp.key

                # Delete the inorder successor from the right subtree
                root.right = _delete(root.right, temp.key)

            return root

        # Update the root after deletion
        self.root = _delete(self.root, key)

    # Function to search for a particular value in the BST
    def search(self, key):

        # Recursive function to search for the given value
        def _search(root, key):

            # Return the node if found, or None if the tree is empty
            if not root or root.key == key:
                return root

            # If the value is smaller, search in the left subtree
            if key < root.key:
                return _search(root.left, key)

            # If the value is greater, search in the right subtree
            else:
                return _search(root.right, key)

        return _search(self.root, key)

    # Inorder Traversal: Left -> Root -> Right
    # Displays BST elements in ascending order
    def inorder(self):
        result = []

        def _inorder(root):
            if root:
                _inorder(root.left)       # Visit left subtree
                result.append(root.key)   # Visit root node
                _inorder(root.right)      # Visit right subtree

        _inorder(self.root)
        return result

    # Preorder Traversal: Root -> Left -> Right
    def preorder(self):
        result = []

        def _preorder(root):
            if root:
                result.append(root.key)   # Visit root node first
                _preorder(root.left)      # Visit left subtree
                _preorder(root.right)     # Visit right subtree

        _preorder(self.root)
        return result

    # Postorder Traversal: Left -> Right -> Root
    def postorder(self):
        result = []

        def _postorder(root):
            if root:
                _postorder(root.left)     # Visit left subtree
                _postorder(root.right)    # Visit right subtree
                result.append(root.key)   # Visit root node last

        _postorder(self.root)
        return result

    # Function to calculate the depth (number of levels) of the tree
    def depth(self):

        def _depth(node):

            # An empty tree has depth 0
            if not node:
                return 0

            # Depth is 1 + maximum depth of left and right subtrees
            return 1 + max(_depth(node.left), _depth(node.right))

        return _depth(self.root)

    # Function to create the mirror image of the binary tree
    def mirror(self):

        def _mirror(node):
            if node:

                # Swap the left and right children recursively
                node.left, node.right = _mirror(node.right), _mirror(node.left)

            return node

        self.root = _mirror(self.root)
        print("Tree mirrored successfully.")

    # Function to create an independent deep copy of the BST
    def copy(self):

        # deepcopy creates a separate copy without sharing nodes
        return copy.deepcopy(self)

    # Function to display parent nodes along with their children
    def display_parents(self):
        result = []

        def _display(root):
            if root:
                children = []

                # Add left child if it exists
                if root.left:
                    children.append(root.left.key)

                # Add right child if it exists
                if root.right:
                    children.append(root.right.key)

                # Store parent and its children if children exist
                if children:
                    result.append((root.key, children))

                # Recursively check left and right subtrees
                _display(root.left)
                _display(root.right)

        _display(self.root)
        return result

    # Function to display all leaf nodes (nodes without children)
    def display_leaves(self):
        leaves = []

        def _leaves(node):
            if node:

                # A node is a leaf if it has no left or right child
                if not node.left and not node.right:
                    leaves.append(node.key)

                # Recursively check both subtrees
                _leaves(node.left)
                _leaves(node.right)

        _leaves(self.root)
        return leaves

    # Function to perform level-order traversal using a queue
    def level_order(self):

        # Return an empty list if the tree has no nodes
        if not self.root:
            return []

        result = []

        # Initialize the queue with the root node
        queue = deque([self.root])

        # Continue until all nodes have been visited
        while queue:

            # Find the number of nodes present at the current level
            level_size = len(queue)
            level_nodes = []

            # Process all nodes at the current level
            for _ in range(level_size):

                # Remove the front node from the queue
                node = queue.popleft()

                # Store the current node's value
                level_nodes.append(node.key)

                # Add left child to the queue if it exists
                if node.left:
                    queue.append(node.left)

                # Add right child to the queue if it exists
                if node.right:
                    queue.append(node.right)

            # Store all nodes belonging to the current level
            result.append(level_nodes)

        return result


# ---------------- MENU-DRIVEN INTERFACE ----------------

# Main function controls the execution of the BST program
def main():

    # Create an empty Binary Search Tree
    bst = BST()

    # Variable to store the copied tree
    copied_bst = None

    # Display the menu repeatedly until the user chooses Exit
    while True:
        print("\n--- Binary Search Tree Operations Menu ---")
        print("1. Insert Node")
        print("2. Delete Node")
        print("3. Search for Node")
        print("4. Display Traversals")
        print("5. Display Tree Depth")
        print("6. Mirror Image of Tree")
        print("7. Copy Tree")
        print("8. Display Parent Nodes with Children")
        print("9. Display Leaf Nodes")
        print("10. Display Tree Level-wise")
        print("11. Exit")

        # Accept the user's menu choice
        choice = input("Enter your choice (1-11): ")

        # Option 1: Insert a new node
        if choice == '1':
            value = int(input("Enter value to insert: "))
            bst.insert(value)

        # Option 2: Delete an existing node
        elif choice == '2':
            value = int(input("Enter value to delete: "))
            bst.delete(value)

        # Option 3: Search for a particular node
        elif choice == '3':
            value = int(input("Enter value to search: "))
            node = bst.search(value)

            # Display whether the value was found or not
            if node:
                print(f"Value {value} found in the tree.")
            else:
                print(f"Value {value} not found.")

        # Option 4: Display all three tree traversals
        elif choice == '4':
            print("Inorder:", bst.inorder())
            print("Preorder:", bst.preorder())
            print("Postorder:", bst.postorder())

        # Option 5: Display the depth of the tree
        elif choice == '5':
            print("Depth of Tree:", bst.depth())

        # Option 6: Convert the tree into its mirror image
        elif choice == '6':
            bst.mirror()
            print("Tree mirrored.")

        # Option 7: Create and display a copy of the tree
        elif choice == '7':
            copied_bst = bst.copy()
            print("Tree copied successfully.")

            if copied_bst:
                print("Copied Tree (Inorder):", copied_bst.inorder())

        # Option 8: Display parent nodes and their children
        elif choice == '8':
            pairs = bst.display_parents()

            if not pairs:
                print("No parent-child pairs (tree may be empty or single node).")
            else:
                print("Parent -> Children")

                # Display each parent with its corresponding children
                for parent, children in pairs:
                    print(f"{parent} -> {children}")

        # Option 9: Display all leaf nodes
        elif choice == '9':
            leaves = bst.display_leaves()
            print("Leaf Nodes:", leaves)

        # Option 10: Display nodes level by level
        elif choice == '10':
            levels = bst.level_order()

            # Display each level with its corresponding nodes
            for i, level in enumerate(levels):
                print(f"Level {i}: {level}")

        # Option 11: Exit the program
        elif choice == '11':
            print("Exiting program.")
            break

        # Handle invalid menu choices
        else:
            print("Invalid choice. Please try again.")


# Execute the main function only when this file is run directly
if __name__ == "__main__":
    main()
