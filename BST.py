# 이진 검색 트리의 노드
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # 1. 삽입
    def insert(self, data):
        self.root = self._insert(self.root, data)

    def _insert(self, node, data):
        if node is None:
            return Node(data)

        if data < node.data:
            node.left = self._insert(node.left, data)
        elif data > node.data:
            node.right = self._insert(node.right, data)

        return node

    # 2. 검색
    def search(self, data):
        node = self.root

        while node is not None:
            if data == node.data:
                return node
            elif data < node.data:
                node = node.left
            else:
                node = node.right

        return None

    # 3. 삭제
    def delete(self, data):
        self.root = self._delete(self.root, data)

    def _delete(self, node, data):
        if node is None:
            return None

        if data < node.data:
            node.left = self._delete(node.left, data)

        elif data > node.data:
            node.right = self._delete(node.right, data)

        else:
            # 경우 1: 왼쪽 자식이 없음
            # 리프 노드라면 None을 반환
            if node.left is None:
                return node.right

            # 경우 2: 오른쪽 자식이 없음
            if node.right is None:
                return node.left

            # 경우 3: 자식이 둘 다 있음
            # 오른쪽 서브트리의 최솟값으로 대체
            successor = node.right

            while successor.left is not None:
                successor = successor.left

            node.data = successor.data

            # 값을 가져온 기존 노드 삭제
            node.right = self._delete(node.right, successor.data)

        return node

    # 4. 중위 순회: 왼쪽 → 현재 노드 → 오른쪽
    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is not None:
            self._inorder(node.left, result)
            result.append(node.data)
            self._inorder(node.right, result)


if __name__ == "__main__":
    tree = BinarySearchTree()

    data = [50, 30, 70, 20, 40, 60, 80]

    for value in data:
        tree.insert(value)

    print("===== 삽입 =====")
    print("삽입 순서:", data)
    print("중위 순회:", tree.inorder())
    print()

    print("===== 검색 =====")
    for value in [40, 90]:
        node = tree.search(value)

        if node is not None:
            print(f"{value}: 검색 성공")
        else:
            print(f"{value}: 검색 실패")
    print()

    print("===== 삭제 =====")

    # 자식이 없는 노드 삭제
    tree.delete(20)
    print("20 삭제:", tree.inorder())

    # 자식이 하나인 노드 삭제
    tree.delete(30)
    print("30 삭제:", tree.inorder())

    # 자식이 둘인 루트 노드 삭제
    tree.delete(50)
    print("50 삭제:", tree.inorder())