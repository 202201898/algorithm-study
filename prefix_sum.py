# 1. 2차원 누적 합 표 생성
def build_prefix_sum(matrix):
    rows = len(matrix)
    cols = len(matrix[0]) if rows > 0 else 0

    # 0번 행과 열을 추가하여 경계 계산을 간단하게 처리
    prefix = [
        [0] * (cols + 1)
        for _ in range(rows + 1)
    ]

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            prefix[i][j] = (
                matrix[i - 1][j - 1]
                + prefix[i - 1][j]
                + prefix[i][j - 1]
                - prefix[i - 1][j - 1]
            )

    return prefix


# 2. 직사각형 구간 합 계산
# 좌표는 1부터 시작하며 양 끝을 모두 포함
def rectangle_sum(prefix, row1, col1, row2, col2):
    rows = len(prefix) - 1
    cols = len(prefix[0]) - 1

    if not (
        1 <= row1 <= row2 <= rows
        and 1 <= col1 <= col2 <= cols
    ):
        raise ValueError("구간 좌표를 확인하세요.")

    return (
        prefix[row2][col2]
        - prefix[row1 - 1][col2]
        - prefix[row2][col1 - 1]
        + prefix[row1 - 1][col1 - 1]
    )


if __name__ == "__main__":
    matrix = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16],
    ]

    prefix = build_prefix_sum(matrix)

    print("===== 원본 행렬 =====")
    for row in matrix:
        print(row)
    print()

    print("===== 누적 합 표 =====")
    for row in prefix:
        print(row)
    print()

    # (시작 행, 시작 열, 끝 행, 끝 열)
    queries = [
        (1, 1, 2, 2),
        (2, 2, 3, 4),
        (1, 1, 4, 4),
    ]

    print("===== 구간 합 =====")

    for row1, col1, row2, col2 in queries:
        result = rectangle_sum(
            prefix, row1, col1, row2, col2
        )

        print(
            f"({row1}, {col1}) ~ "
            f"({row2}, {col2}): {result}"
        )