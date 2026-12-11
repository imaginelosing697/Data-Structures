from collections import deque  # Import deque for implementing BFS queue
import heapq  # Import heapq for implementing the priority queue in A*


# Define possible movement directions: right, left, down, and up
DIRS = [(0,1),(0,-1),(1,0),(-1,0)]


# Utility function to display the maze with the final path
def print_maze(maze, path):

    # Create a copy of the original maze to avoid changing it
    maze_copy = [row[:] for row in maze]

    # Traverse all coordinates present in the path
    for (x,y) in path:

        # Mark the path with '*' except the Start and Goal positions
        if maze_copy[x][y] not in ('S','G'):
            maze_copy[x][y] = '*'

    # Display each row of the maze
    for row in maze_copy:
        print(' '.join(row))

    print()


# Breadth First Search (BFS) Algorithm
def bfs(maze, start, goal):

    # Get the number of rows and columns in the maze
    n, m = len(maze), len(maze[0])

    # Create a queue and insert the starting position
    queue = deque([start])

    # Mark the starting position as visited
    visited = set([start])

    # Dictionary to store the parent of each visited cell
    parent = {}

    # Continue searching while the queue is not empty
    while queue:

        # Remove the first position from the queue
        x,y = queue.popleft()

        # Check whether the current position is the goal
        if (x,y) == goal:

            # Create an empty list to store the final path
            path = []

            # Trace the path backwards using the parent dictionary
            while (x,y) != start:
                path.append((x,y))
                x,y = parent[(x,y)]

            # Add the starting position to the path
            path.append(start)

            # Reverse the path to get Start-to-Goal order
            return path[::-1]

        # Explore all four possible movement directions
        for dx,dy in DIRS:

            # Calculate the coordinates of the neighboring cell
            nx, ny = x+dx, y+dy

            # Check whether the neighbor is inside the maze,
            # is not a wall, and has not already been visited
            if 0<=nx<n and 0<=ny<m and maze[nx][ny] != '#' and (nx,ny) not in visited:

                # Mark the neighboring cell as visited
                visited.add((nx,ny))

                # Store the current cell as the neighbor's parent
                parent[(nx,ny)] = (x,y)

                # Add the neighbor to the queue for future exploration
                queue.append((nx,ny))

    # Return None if no path exists
    return None


# Heuristic function used by the A* algorithm
def heuristic(a,b):

    # Calculate Manhattan distance between two positions
    # It is the sum of horizontal and vertical distances
    return abs(a[0]-b[0]) + abs(a[1]-b[1])


# A* Search Algorithm
def astar(maze, start, goal):

    # Get the number of rows and columns in the maze
    n, m = len(maze), len(maze[0])

    # Create an empty priority queue
    open_list = []

    # Insert the starting position with its estimated total cost
    # f(n) = g(n) + h(n)
    heapq.heappush(open_list, (0+heuristic(start,goal), 0, start))

    # Dictionary to store the parent of each position
    parent = {}

    # Dictionary to store the actual cost from Start to each position
    # Initial cost of the starting position is zero
    g_score = {start: 0}

    # Continue searching while the priority queue is not empty
    while open_list:

        # Remove the position having the lowest estimated total cost
        _, g, current = heapq.heappop(open_list)

        # Check whether the current position is the goal
        if current == goal:

            # Create an empty list to store the final path
            path = []

            # Trace the path backwards using the parent dictionary
            while current != start:
                path.append(current)
                current = parent[current]

            # Add the starting position
            path.append(start)

            # Reverse the path to get Start-to-Goal order
            return path[::-1]

        # Explore all four possible movement directions
        for dx,dy in DIRS:

            # Calculate the neighboring cell coordinates
            nx, ny = current[0]+dx, current[1]+dy

            # Check whether the neighbor is inside the maze and not a wall
            if 0<=nx<n and 0<=ny<m and maze[nx][ny] != '#':

                # Store the neighboring position as a tuple
                neighbor = (nx,ny)

                # Calculate the actual cost of reaching the neighbor
                # Each movement has a cost of 1
                tentative_g = g + 1

                # Check whether this path is better than the previously known path
                if tentative_g < g_score.get(neighbor, float('inf')):

                    # Update the actual cost of reaching the neighbor
                    g_score[neighbor] = tentative_g

                    # Calculate estimated total cost
                    # f(n) = g(n) + h(n)
                    f = tentative_g + heuristic(neighbor,goal)

                    # Insert the neighbor into the priority queue
                    heapq.heappush(open_list, (f, tentative_g, neighbor))

                    # Store the current position as the neighbor's parent
                    parent[neighbor] = current

    # Return None if no path exists
    return None


# ----------------- MAIN DRIVER -----------------

# Main function to control the Maze Navigation System
def main():

    # Display the program heading
    print("Maze Navigation System (Static & Dynamic)")

    # Accept the number of rows and columns from the user
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    # Display instructions for entering the maze
    print("\nEnter maze row by row without space:")
    print("Use S for Start, G for Goal, # for Wall, . for Free Path")

    # Create an empty list to store the maze
    maze = []

    # Initialize Start and Goal positions
    start = goal = None

    # Accept each row of the maze
    for i in range(rows):

        # Convert the entered row into a list of characters
        row = list(input(f"Row {i+1}: ").strip())

        # Add the row to the maze
        maze.append(row)

        # Check every column to locate Start and Goal
        for j in range(cols):

            # Store the coordinates of the starting position
            if row[j] == 'S':
                start = (i,j)

            # Store the coordinates of the goal position
            if row[j] == 'G':
                goal = (i,j)

    # Check whether both Start and Goal are present
    if not start or not goal:
        print("Error: Maze must contain Start (S) and Goal (G).")
        return

    # Display the menu repeatedly until the user exits
    while True:
        print("\nMenu:")
        print("1. Solve using BFS")
        print("2. Solve using A*")
        print("3. Modify Maze (Dynamic)")
        print("4. Exit")

        # Accept the user's menu choice
        choice = input("Enter choice: ")

        # Option 1: Solve the maze using BFS
        if choice == '1':

            print("\nSolving with BFS...")

            # Call BFS and store the returned path
            path = bfs(maze, start, goal)

            # Check whether a valid path was found
            if path:
                print_maze(maze, path)
            else:
                print("No path found by BFS.")

        # Option 2: Solve the maze using A* Search
        elif choice == '2':

            print("\nSolving with A* Search...")

            # Call A* and store the returned path
            path = astar(maze, start, goal)

            # Check whether a valid path was found
            if path:
                print_maze(maze, path)
            else:
                print("No path found by A*.")

        # Option 3: Modify the maze dynamically
        elif choice == '3':

            print("\nModify Maze:")

            # Accept the row and column indices to modify
            r = int(input("Enter row index (0-based): "))
            c = int(input("Enter col index (0-based): "))

            # Accept the new value (# for wall or . for free path)
            val = input("Enter new value (# for wall, . for free): ").strip()

            # Do not allow modification of Start or Goal positions
            if maze[r][c] not in ('S','G'):
                maze[r][c] = val

            # Display the updated maze
            print("Updated Maze:")
            print_maze(maze, [])

        # Option 4: Exit the program
        elif choice == '4':

            print("Exiting program.")
            break

        # Handle invalid menu choices
        else:
            print("Invalid choice!")


# Check whether the program is executed directly
if __name__ == "__main__":

    # Start program execution
    main()
