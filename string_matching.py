# 1. 단순 검색
def brute_force(text, pattern):
    n = len(text)
    m = len(pattern)
    positions = []

    for start in range(n - m + 1):
        j = 0

        while j < m and text[start + j] == pattern[j]:
            j += 1

        if j == m:
            positions.append(start)

    return positions


# 2. KMP

# 각 접두사에서 접두사와 접미사가 일치하는 최대 길이 계산
# 단, 접두사 전체 자체는 제외
def build_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1

        elif length > 0:
            length = lps[length - 1]

        else:
            lps[i] = 0
            i += 1

    return lps


def kmp(text, pattern):
    n = len(text)
    m = len(pattern)

    if m == 0:
        return list(range(n + 1))

    lps = build_lps(pattern)
    positions = []
    i = 0
    j = 0

    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1

            if j == m:
                positions.append(i - m)

                # 겹쳐서 등장하는 패턴도 찾기
                j = lps[j - 1]

        elif j > 0:
            j = lps[j - 1]

        else:
            i += 1

    return positions


# 3. 보이어–무어

# Bad Character: 각 문자의 가장 오른쪽 위치 저장
def build_bad_character(pattern):
    last = {}

    for i in range(len(pattern)):
        last[pattern[i]] = i

    return last


# Good Suffix 이동 거리 계산
def build_good_suffix(pattern):
    m = len(pattern)
    shift = [0] * (m + 1)
    border = [0] * (m + 1)

    i = m
    j = m + 1
    border[i] = j

    # 일치한 접미부를 패턴 내부에서 다시 맞출 수 있는 위치 탐색
    while i > 0:
        while j <= m and pattern[i - 1] != pattern[j - 1]:
            if shift[j] == 0:
                shift[j] = j - i

            j = border[j]

        i -= 1
        j -= 1
        border[i] = j

    # 내부에서 맞출 수 없다면 접두사와 맞추도록 이동
    j = border[0]

    for i in range(m + 1):
        if shift[i] == 0:
            shift[i] = j

        if i == j:
            j = border[j]

    return shift


def boyer_moore(text, pattern):
    n = len(text)
    m = len(pattern)

    if m == 0:
        return list(range(n + 1))

    last = build_bad_character(pattern)
    shift = build_good_suffix(pattern)

    positions = []
    start = 0

    while start <= n - m:
        # 패턴의 오른쪽 끝부터 비교
        j = m - 1

        while j >= 0 and pattern[j] == text[start + j]:
            j -= 1

        if j < 0:
            # 패턴 전체 일치
            positions.append(start)
            start += shift[0]

        else:
            # 불일치 문자가 패턴에 없으면 위치를 -1로 처리
            bad_character_shift = (
                j - last.get(text[start + j], -1)
            )

            # j 다음부터 끝까지 일치한 접미부를 기준으로 이동
            good_suffix_shift = shift[j + 1]

            # 두 규칙 중 더 큰 이동 거리 선택
            start += max(
                1,
                bad_character_shift,
                good_suffix_shift
            )

    return positions


if __name__ == "__main__":
    examples = [
        ("ABABABA", "ABA"),
        ("BAABAABAB", "BAABAB"),
        ("AAAAA", "AAA"),
        ("HELLO WORLD", "JAVA"),
    ]

    algorithms = [
        ("단순 검색", brute_force),
        ("KMP", kmp),
        ("보이어–무어", boyer_moore),
    ]

    for text, pattern in examples:
        print("본문:", text)
        print("패턴:", pattern)

        for name, function in algorithms:
            positions = function(text, pattern)
            print(f"{name}: {positions}")

        print()