# 물건: (이름, 무게, 이익)
items = [
    ("물건1", 3, 15),
    ("물건2", 5, 20),
    ("물건3", 3, 9),
    ("물건4", 4, 14),
]


# 1. 분할 가능 배낭: 그리디
def fractional_knapsack(items, capacity):
    sorted_items = sorted(
        items,
        key=lambda item: item[2] / item[1],
        reverse=True
    )

    total_benefit = 0
    total_weight = 0
    selected = []

    for name, weight, benefit in sorted_items:
        remaining = capacity - total_weight

        if remaining == 0:
            break

        taken_weight = min(weight, remaining)
        ratio = taken_weight / weight

        total_weight += taken_weight
        total_benefit += benefit * ratio
        selected.append((name, ratio))

    return total_benefit, total_weight, selected


# 2. 분할 불가능 배낭: 그리디
# 최적해를 보장하지 않음
def greedy_knapsack(items, capacity):
    sorted_items = sorted(
        items,
        key=lambda item: item[2] / item[1],
        reverse=True
    )

    total_benefit = 0
    total_weight = 0
    selected = []

    for name, weight, benefit in sorted_items:
        if total_weight + weight <= capacity:
            total_weight += weight
            total_benefit += benefit
            selected.append(name)

    return total_benefit, total_weight, selected


# 3. 분할 불가능 배낭: DP
# 무게와 용량은 정수라고 가정
def zero_one_knapsack(items, capacity):
    n = len(items)

    # dp[i][w]: 앞의 i개 물건을 고려하고 용량이 w일 때 최대 이익
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name, weight, benefit = items[i - 1]

        for w in range(capacity + 1):
            if weight > w:
                dp[i][w] = dp[i - 1][w]
            else:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - weight] + benefit
                )

    # 선택한 물건 추적
    selected = []
    remaining = capacity

    for i in range(n, 0, -1):
        if dp[i][remaining] != dp[i - 1][remaining]:
            name, weight, benefit = items[i - 1]
            selected.append(name)
            remaining -= weight

    selected.reverse()
    total_weight = capacity - remaining

    return dp[n][capacity], total_weight, selected


if __name__ == "__main__":
    capacity = 10

    print("===== 분할 가능 배낭: 그리디 =====")
    benefit, weight, selected = fractional_knapsack(items, capacity)

    for name, ratio in selected:
        print(f"{name}: {ratio * 100:g}% 선택")
    print(f"총 무게: {weight:g}")
    print(f"총 이익: {benefit:g}")

    print("\n===== 분할 불가능 배낭: 그리디 =====")
    benefit, weight, selected = greedy_knapsack(items, capacity)

    print("선택한 물건:", ", ".join(selected))
    print("총 무게:", weight)
    print("총 이익:", benefit)

    print("\n===== 분할 불가능 배낭: DP =====")
    benefit, weight, selected = zero_one_knapsack(items, capacity)

    print("선택한 물건:", ", ".join(selected))
    print("총 무게:", weight)
    print("총 이익:", benefit)