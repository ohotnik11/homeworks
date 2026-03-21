with open("input.txt") as f:
    W, n = map(int, f.readline().split())

    items = []
    for i in range(n):
        w, v = map(int, f.readline().split())
        items.append((w, v))

dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]


for i in range(1, n + 1):
    for w in range(1, W + 1):
        if items[i - 1][0] <= w:
            dp[i][w] = max(
                dp[i - 1][w],
                #    на одун вещь меньше и на вес нашего предмета меньше
                dp[i - 1][w - items[i - 1][0]] + items[i - 1][1],
            )
        else:
            dp[i][w] = dp[i - 1][w]


print(dp[n][W])
