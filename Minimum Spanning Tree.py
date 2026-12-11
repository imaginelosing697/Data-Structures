# Import heapq module to implement a priority queue (min-heap)
# It is used in Prim's Algorithm to select the minimum-weight edge
import heapq


# Graph class represents the college campus using buildings as vertices
# and distances between buildings as weighted edges
class Graph:
    def __init__(self):
        self.V = 0

        self.nodes = {}         # Maps building index to building name
        self.node_indices = {}  # Maps building name to its index

        self.graph = []         # Stores edges as (source, destination, weight) for Kruskal's Algorithm
        self.adj_list = {}      # Stores connected vertices and weights for Prim's Algorithm

    # Function to add a new building (vertex) to the graph
    def add_building(self, name):

        # Check whether the building already exists
        if name in self.node_indices:
            print(f"Building '{name}' already exists.")
            return

        # Assign a unique index to the new building
        self.nodes[self.V] = name

        # Store the building name and its corresponding index
        self.node_indices[name] = self.V

        # Initialize an empty adjacency list for the new building
        self.adj_list[self.V] = []

        # Increase the total number of vertices
        self.V += 1

        print(f"Building '{name}' added successfully.")

    # Function to add a weighted edge (distance) between two buildings
    def add_distance(self, b1, b2, distance):

        # Check whether both buildings exist in the graph
        if b1 not in self.node_indices or b2 not in self.node_indices:
            print("One or both buildings not found.")
            return

        # Get the index of both buildings
        u = self.node_indices[b1]
        v = self.node_indices[b2]

        # Add the edge to the edge list used by Kruskal's Algorithm
        self.graph.append([u, v, distance])

        # Add the connection to the adjacency list
        # Since the graph is undirected, add the edge in both directions
        self.adj_list[u].append((v, distance))
        self.adj_list[v].append((u, distance))

        print(f"Distance of {distance} meters added between '{b1}' and '{b2}'.")

    # Function to display all buildings and their connected buildings
    def display_graph(self):
        print("\n--- Campus Map ---")

        # Traverse through each vertex in the adjacency list
        for u in self.adj_list:

            # Get the name of the current building
            building = self.nodes[u]

            print(f"{building} is connected to:")

            # Display all neighbouring buildings and their distances
            for v, w in self.adj_list[u]:
                print(f"  -> {self.nodes[v]} ({w} meters)")

        print()

    # --------- KRUSKAL'S ALGORITHM ---------

    # Function to find the representative (root) of a set
    # Path compression makes future searches faster
    def find(self, parent, i):

        # If the current vertex is not its own parent,
        # recursively find its root and update its parent
        if parent[i] != i:
            parent[i] = self.find(parent, parent[i])

        return parent[i]

    # Function to combine two disjoint sets using Union by Rank
    def union(self, parent, rank, xroot, yroot):

        # Attach the tree with smaller rank below the tree with greater rank
        if rank[xroot] < rank[yroot]:
            parent[xroot] = yroot

        elif rank[xroot] > rank[yroot]:
            parent[yroot] = xroot

        # If both trees have the same rank, attach one below the other
        # and increase the rank of the new root
        else:
            parent[yroot] = xroot
            rank[xroot] += 1

    # Function to find the Minimum Spanning Tree using Kruskal's Algorithm
    def kruskal_mst(self):
        result = []         # Stores the edges included in the MST
        i = 0               # Tracks the current edge being considered
        e = 0               # Counts the number of edges selected in the MST
        total_weight = 0    # Stores the total distance of the MST

        # Sort all edges in ascending order of their weights
        self.graph.sort(key=lambda x: x[2])

        # Initially, every vertex belongs to its own separate set
        parent = [i for i in range(self.V)]

        # Initialize the rank of every vertex to zero
        rank = [0] * self.V

        # An MST of V vertices contains exactly V-1 edges
        # Continue until the MST is complete or all edges are checked
        while e < self.V - 1 and i < len(self.graph):

            # Get the next edge (source, destination, weight)
            u, v, w = self.graph[i]
            i += 1

            # Find the representative of both endpoint vertices
            x = self.find(parent, u)
            y = self.find(parent, v)

            # If both vertices belong to different sets,
            # adding this edge will not create a cycle
            if x != y:

                # Include the edge in the Minimum Spanning Tree
                result.append((u, v, w))

                # Combine the two sets
                self.union(parent, rank, x, y)

                # Increase the selected edge count
                e += 1

                # Add the edge weight to the total distance
                total_weight += w

        # Display the Minimum Spanning Tree
        print("\nMinimum Spanning Tree (Kruskal's Algorithm):")

        for u, v, w in result:
            print(f"{self.nodes[u]} - {self.nodes[v]}: {w} meters")

        print("Total Distance:", total_weight, "meters")

    # --------- PRIM'S ALGORITHM ---------

    # Function to find the Minimum Spanning Tree using Prim's Algorithm
    def prim_mst(self):

        # Check whether the graph contains any vertices
        if self.V == 0:
            print("Graph is empty.")
            return

        # Keeps track of vertices already included in the MST
        visited = [False] * self.V

        # Initialize the min-heap with the starting vertex (index 0)
        # Tuple format: (weight, current vertex, parent vertex)
        min_heap = [(0, 0, -1)]

        result = []          # Stores the edges included in the MST
        total_weight = 0     # Stores the total distance of the MST

        # Continue until the priority queue becomes empty
        while min_heap:

            # Extract the edge having the minimum weight
            weight, u, parent = heapq.heappop(min_heap)

            # Skip the vertex if it has already been visited
            if visited[u]:
                continue

            # Mark the current vertex as visited
            visited[u] = True

            # If the vertex has a parent, include the connecting edge in the MST
            # The starting vertex has parent -1, so it is not added as an edge
            if parent != -1:
                result.append((parent, u, weight))

                # Update the total distance of the MST
                total_weight += weight

            # Explore all neighbouring vertices of the current vertex
            for v, w in self.adj_list[u]:

                # Consider only vertices that have not been visited
                if not visited[v]:

                    # Insert the neighbouring edge into the min-heap
                    # The edge with the smallest weight will be selected first
                    heapq.heappush(min_heap, (w, v, u))

        # Display the Minimum Spanning Tree
        print("\nMinimum Spanning Tree (Prim's Algorithm):")

        for u, v, w in result:
            print(f"{self.nodes[u]} - {self.nodes[v]}: {w} meters")

        print("Total Distance:", total_weight, "meters")


# ---------------------------
# MAIN MENU-DRIVEN PROGRAM
# ---------------------------

# Main function controls the execution of the graph program
def main():

    # Create an empty Graph object
    g = Graph()

    # Display the menu repeatedly until the user exits
    while True:
        print("\n--- College Campus Graph Menu ---")
        print("1. Add Building")
        print("2. Add Distance Between Buildings")
        print("3. Display Campus Map")
        print("4. Minimum Spanning Tree (Kruskal's Algorithm)")
        print("5. Minimum Spanning Tree (Prim's Algorithm)")
        print("6. Exit")

        # Accept the user's menu choice
        choice = input("Enter your choice (1-6): ")

        # Option 1: Add a new building to the graph
        if choice == '1':
            name = input("Enter building name: ").strip()
            g.add_building(name)

        # Option 2: Add distance between two existing buildings
        elif choice == '2':
            b1 = input("Enter first building name: ").strip()
            b2 = input("Enter second building name: ").strip()

            # Handle invalid distance input
            try:
                distance = int(input("Enter distance in meters: "))
                g.add_distance(b1, b2, distance)

            except ValueError:
                print("Invalid distance. Please enter an integer.")

        # Option 3: Display the complete campus graph
        elif choice == '3':
            g.display_graph()

        # Option 4: Find the MST using Kruskal's Algorithm
        elif choice == '4':
            g.kruskal_mst()

        # Option 5: Find the MST using Prim's Algorithm
        elif choice == '5':
            g.prim_mst()

        # Option 6: Exit the program
        elif choice == '6':
            print("Exiting program.")
            break

        # Handle invalid menu choices
        else:
            print("Invalid choice. Please try again.")


# Execute the main function only when this file is run directly
if __name__ == "__main__":
    main()
