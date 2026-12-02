import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
queries = [int(x) for x in input_data[1:]]

for N in queries:
    results = []

    def dfs(current_str, last_digit, N=N, results=results):
        if len(current_str) == N:
            results.append(current_str)
            return

        for d in range(last_digit, 10):
            dfs(current_str + str(d), d, N, results)

    for first_digit in range(1, 10):
        dfs(str(first_digit), first_digit, N, results)

    print(*results)
