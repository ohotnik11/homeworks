with open("input.txt") as f:
    W, n = map(int, f.readline().split())

    items = []
    for i in range(n):
        w, v = map(int, f.readline().split())
        items.append((w, v))

dp = [0 for _ in range(W + 1)]


class StateOfBackpack:
    def __init__(self, items):
        self.count = {item: 0 for item in items}

    def add_item(self, item):
        self.count[item] += 1


state = StateOfBackpack(items)

for w in range(1, W + 1):
    for item in items:
        if item[0] <= w and dp[w - item[0]] + item[1] > dp[w]:
            dp[w] = dp[w - item[0]] + item[1]
            state.add_item(item)

print(dp[W])
print(state.count)
