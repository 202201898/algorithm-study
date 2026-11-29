def lcs(text1, text2):
    m = len(text1)
    n = len(text2)

    # dp[i][j]:
    # text1의 앞 i글자와 text2의 앞 j글자의 LCS 길이
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # 1. LCS 길이 계산
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(
                    dp[i - 1][j],
                    dp[i][j - 1]
                )

    # 2. 표를 거꾸로 따라가며 LCS 복원
    result = []
    i = m
    j = n

    while i > 0 and j > 0:
        if text1[i - 1] == text2[j - 1]:
            result.append(text1[i - 1])
            i -= 1
            j -= 1

        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1

        else:
            j -= 1

    # 뒤에서부터 찾았으므로 순서를 뒤집음
    result.reverse()

    return dp[m][n], "".join(result)


if __name__ == "__main__":
    examples = [
        ("ABCBDAB", "BDCABA"),
        ("HELLO", "YELLOW"),
        ("ABC", "DEF"),
    ]

    for text1, text2 in examples:
        length, sequence = lcs(text1, text2)

        print("문자열1:", text1)
        print("문자열2:", text2)
        print("LCS 길이:", length)
        print("LCS:", sequence)
        print()