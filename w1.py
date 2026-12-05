from collections import deque
import sys


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    res = []
    idx = 1
    for _ in range(n):
        row = [int(x) for x in data[idx: idx + n]]
        res.append(row)
        idx += n

    start = int(data[idx]) - 1
    end = int(data[idx + 1]) - 1

    d = [-1] * n
    d[start] = 0
    q = deque([start])
    while q:
        curr = q.popleft()
        if curr == end:
            break
        for el in range(n):
            if res[curr][el] == 1 and d[el] == -1:
                d[el] = d[curr] + 1
                q.append(el)
    print(d[end])


if __name__ == '__main__':
    main()
