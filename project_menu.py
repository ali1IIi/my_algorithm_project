# tarahi algorythm project
import heapq

def dijkstra(graph, start_node, num_nodes):
    """
    Executes Dijkstra's algorithm to find the shortest paths from a start node.
    """
    distances = {node: float('inf') for node in range(num_nodes)}
    distances[start_node] = 0
    priority_queue = [(0, start_node)] 

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph.get(current_node, []):
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return [distances[node] for node in range(num_nodes)]

def run_dijkstra_solver():
    print("\n--- Section 1: Find the Shortest Path ---")
    try:
        start_node = int(input("Please enter the starting node: "))
        num_nodes = int(input("Please enter the number of nodes: "))

        graph = {i: [] for i in range(num_nodes)}
        print(f"Please enter the edges in the format of 'i j w' (source destination weight). Enter -1 to finish:")

        while True:
            edge_input = input(">")
            if edge_input == "-1":
                break
            parts = edge_input.split()
            if len(parts) == 3:
                i, j, w = map(int, parts)
                if 0 <= i < num_nodes and 0 <= j < num_nodes:
                    graph[i].append((j, w))
                else:
                    print("Invalid node index. Please enter nodes within the range [0, num_nodes-1].")
            else:
                print("Invalid format. Please enter 'i j w' or -1.")

        shortest_distances = dijkstra(graph, start_node, num_nodes)
        display_distances = [d if d != float('inf') else 'inf' for d in shortest_distances]
        print(f"Shortest distances: {display_distances}")
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
    except Exception as e:
        print(f"An error occurred: {e}")

def longest_common_substring(s1, s2):
    """
    Finds the length of the longest common substring between two strings.
    """
    m = len(s1)
    n = len(s2)
    
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_length = 0

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                max_length = max(max_length, dp[i][j])
            else:
                dp[i][j] = 0
                
    return max_length

def run_lcs_finder():
    print("\n--- Section 2: Find the Longest Common Substring ---")
    first_string = input("Please enter the first string: ")
    second_string = input("Please enter the second string: ")

    length = longest_common_substring(first_string, second_string)
    print(f"Length of longest common substring: {length}")

def calculate_max_profit(time_limit, tasks_rewards):
    """
    Calculates the maximum possible profit given a time limit and task rewards.
    Assumes each task consumes one unit of time.
    """
    num_tasks = len(tasks_rewards)
    
    dp = [0] * (time_limit + 1)

    for reward in tasks_rewards:
        for t in range(time_limit, 0, -1):
            if t >= 1: 
                dp[t] = max(dp[t], dp[t-1] + reward)
                
    return dp[time_limit]

def run_max_profit_calculator():
    print("\n--- Section 3: Calculate Maximum Possible Profit ---")
    try:
        time_limit = int(input("Please enter the time limit: "))
        num_tasks = int(input("Please enter the number of tasks: "))

        tasks_rewards = []
        print("Please enter the rewards for each task:")
        for i in range(num_tasks):
            while True:
                try:
                    reward_input = input(f"Reward for task #{i}: ")
                    reward = int(reward_input)
                    tasks_rewards.append(reward)
                    break
                except ValueError:
                    print("Invalid reward. Please enter an integer.")

        max_profit = calculate_max_profit(time_limit, tasks_rewards)
        print(f"Maximum profit: {max_profit}")
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
    except Exception as e:
        print(f"An error occurred: {e}")

def main_menu():
    print("--- Final Project: Algorithms Design and Analysis ---")
    while True:
        print("\nPlease select a section:")
        print("1. Find the Shortest Path (Dijkstra)")
        print("2. Find the Longest Common Substring")
        print("3. Calculate Maximum Possible Profit")
        print("4. Exit")

        choice = input("Your choice (1-4): ")

        if choice == '1':
            run_dijkstra_solver()
        elif choice == '2':
            run_lcs_finder()
        elif choice == '3':
            run_max_profit_calculator()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == '__main__':
    main_menu()