import heapq

# --- بخش 1: پیدا کردن کوتاه‌ترین مسیر (دایجسترا) ---
def dijkstra(graph, start_node, num_nodes):
    """
    الگوریتم دایجسترا را برای یافتن کوتاه‌ترین مسیرها از گره شروع اجرا می‌کند.
    """
    distances = {node: float('inf') for node in range(num_nodes)}
    distances[start_node] = 0
    priority_queue = [(0, start_node)] # (فاصله, گره)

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
    print("\n--- بخش ۱: پیدا کردن کوتاه‌ترین مسیر ---")
    try:
        start_node = int(input("Please enter the starting node: ")) [cite: 2]
        num_nodes = int(input("Please enter the number of nodes: ")) [cite: 2]

        graph = {i: [] for i in range(num_nodes)}
        print(f"Please enter the edges in the format of 'i j w' (source destination weight). Enter -1 to finish:") [cite: 2]

        while True:
            edge_input = input(">") [cite: 2]
            if edge_input == "-1": [cite: 2]
                break
            i, j, w = map(int, edge_input.split()) [cite: 2]
            if 0 <= i < num_nodes and 0 <= j < num_nodes:
                graph[i].append((j, w))
            else:
                print("Invalid node index. Please enter nodes within the range [0, num_nodes-1].")
        
        shortest_distances = dijkstra(graph, start_node, num_nodes)
        display_distances = [d if d != float('inf') else 'inf' for d in shortest_distances]
        print(f"Shortest distances: {display_distances}") [cite: 2]
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
    except Exception as e:
        print(f"An error occurred: {e}")

# --- بخش 2: پیدا کردن طولانی‌ترین زیررشته مشترک ---
def longest_common_substring(s1, s2):
    """
    طول طولانی‌ترین زیررشته مشترک بین دو رشته را پیدا می‌کند.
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
    print("\n--- بخش ۲: پیدا کردن طولانی‌ترین زیررشته مشترک ---")
    first_string = input("Please enter the first string: ") [cite: 2]
    second_string = input("Please enter the second string: ") [cite: 2]

    length = longest_common_substring(first_string, second_string)
    print(f"Length of longest common substring: {length}") [cite: 2]

# --- بخش 3: محاسبه بیشترین سود ممکن از تسک‌ها ---
def calculate_max_profit(time_limit, tasks_rewards):
    """
    بیشترین سود ممکن را با توجه به محدودیت زمانی و پاداش‌های تسک محاسبه می‌کند.
    فرض می‌شود هر تسک یک واحد زمان مصرف می‌کند.
    """
    num_tasks = len(tasks_rewards)
    
    dp = [0] * (time_limit + 1)

    for reward in tasks_rewards:
        for t in range(time_limit, 0, -1):
            if t >= 1: 
                dp[t] = max(dp[t], dp[t-1] + reward)
                
    return dp[time_limit]

def run_max_profit_calculator():
    print("\n--- بخش ۳: محاسبه بیشترین سود ممکن ---")
    try:
        time_limit = int(input("Please enter the time limit: ")) [cite: 3]
        num_tasks = int(input("Please enter the number of tasks: ")) [cite: 3]

        tasks_rewards = []
        print("Please enter the rewards for each task:") [cite: 3]
        for i in range(num_tasks):
            while True:
                try:
                    reward_input = input(f"Reward for task #{i}: ") [cite: 3]
                    reward = int(reward_input)
                    tasks_rewards.append(reward)
                    break
                except ValueError:
                    print("Invalid reward. Please enter an integer.")

        max_profit = calculate_max_profit(time_limit, tasks_rewards)
        print(f"Maximum profit: {max_profit}") [cite: 3]
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
    except Exception as e:
        print(f"An error occurred: {e}")

# --- منوی اصلی ---
def main_menu():
    print("--- پروژه پایان‌ترم: طراحی و تحلیل الگوریتم‌ها ---") [cite: 1]
    while True:
        print("\nلطفاً یک بخش را انتخاب کنید:")
        print("1. پیدا کردن کوتاه‌ترین مسیر (دایجسترا)") [cite: 1]
        print("2. پیدا کردن طولانی‌ترین زیررشته مشترک") [cite: 1]
        print("3. محاسبه بیشترین سود ممکن") [cite: 1]
        print("4. خروج")

        choice = input("انتخاب شما (1-4): ")

        if choice == '1':
            run_dijkstra_solver()
        elif choice == '2':
            run_lcs_finder()
        elif choice == '3':
            run_max_profit_calculator()
        elif choice == '4':
            print("خداحافظ!")
            break
        else:
            print("انتخاب نامعتبر. لطفاً یک عدد بین 1 تا 4 وارد کنید.")

if __name__ == '__main__':
    main_menu()