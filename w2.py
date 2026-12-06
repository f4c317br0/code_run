import sys

sys.setrecursionlimit(2000)


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    adj = []
    idx = 1
    for _ in range(n):
        adj.append([int(x) for x in input_data[idx:idx + n]])
        idx += n
    visited = [False] * n
    parent = [-1] * n
    cycle_start = -1
    cycle_end = -1

    def dfs(v, p):
        nonlocal cycle_start, cycle_end
        visited[v] = True
        parent[v] = p
        for u in range(n):
            if adj[v][u] == 1:
                if u == p:
                    continue
                if visited[u]:
                    cycle_start = u
                    cycle_end = v
                    return True
                if dfs(u, v):
                    return True
        return False

    for i in range(n):
        if not visited[i]:
            if dfs(i, -1):
                break
    if cycle_start == -1:
        print("NO")
    else:
        print("YES")
        cycle = []
        curr = cycle_end
        while curr != cycle_start:
            cycle.append(curr + 1)
            curr = parent[curr]
        cycle.append(cycle_start + 1)

        print(len(cycle))
        print(*(cycle))


if __name__ == '__main__':
    solve()
