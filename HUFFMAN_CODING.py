import heapq
from collections import Counter
from itertools import count


# 허프만 트리의 노드
class Node:
    def __init__(self, char=None, left=None, right=None):
        self.char = char
        self.left = left
        self.right = right


# 1. 허프만 트리 생성
def build_tree(text):
    frequencies = Counter(text)
    heap = []
    order = count()

    for char, frequency in frequencies.items():
        # 빈도가 같으면 삽입 순서로 비교
        heapq.heappush(heap, (frequency, next(order), Node(char)))

    while len(heap) > 1:
        # 빈도가 가장 작은 두 노드 선택
        freq1, _, left = heapq.heappop(heap)
        freq2, _, right = heapq.heappop(heap)

        # 두 노드를 하나의 부모 노드로 합침
        parent = Node(left=left, right=right)

        heapq.heappush(
            heap,
            (freq1 + freq2, next(order), parent)
        )

    return heap[0][2] if heap else None


# 2. 문자별 허프만 코드 생성
def build_codes(node, prefix="", codes=None):
    if codes is None:
        codes = {}

    if node is None:
        return codes

    if node.char is not None:
        # 문자 종류가 하나뿐이면 "0"을 부여
        codes[node.char] = prefix or "0"
        return codes

    build_codes(node.left, prefix + "0", codes)
    build_codes(node.right, prefix + "1", codes)

    return codes


# 3. 인코딩: 문자열 → 비트 문자열
def encode(text, codes):
    return "".join(codes[char] for char in text)


# 4. 디코딩: 비트 문자열 → 원래 문자열
# encode()가 생성한 정상적인 비트 문자열을 입력받음
def decode(bits, root):
    if root is None:
        return ""

    # 문자 종류가 하나뿐인 경우
    if root.char is not None:
        return root.char * len(bits)

    result = []
    node = root

    for bit in bits:
        if bit == "0":
            node = node.left
        else:
            node = node.right

        # 리프 노드에 도착하면 문자 복원
        if node.char is not None:
            result.append(node.char)
            node = root

    return "".join(result)


if __name__ == "__main__":
    text = "aaabaacdd"

    root = build_tree(text)
    codes = build_codes(root)

    encoded = encode(text, codes)
    decoded = decode(encoded, root)

    print("원본 문자열:", text)
    print()

    print("===== 문자별 허프만 코드 =====")
    for char in sorted(codes):
        print(f"{char}: {codes[char]}")
    print()

    print("===== 인코딩 / 디코딩 =====")
    print("인코딩:", encoded)
    print("디코딩:", decoded)
    print("복원 성공:", text == decoded)
    print()

    print("===== 비트 수 비교 =====")
    # 영문 소문자 ASCII 기준
    print("ASCII:", len(text) * 8, "bits")
    print("허프만:", len(encoded), "bits")