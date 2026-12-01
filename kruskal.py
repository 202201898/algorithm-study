# Union-Find: 정점들이 같은 집합에 속하는지 확인
class DisjointSet:
    def __init__(self, vertices):
        self.parent = {vertex: vertex for vertex in vertices}
        self.size = {vertex: 1 for vertex in vertices}

    def find(self, vertex):
        # 경로 압축: 대표 정점을 바로 가리키도록 변경
        if self.parent[vertex] != vertex:
            self.parent[vertex] = self.find(self.parent[vertex])

        return self.parent[vertex]

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        # 이미 같은 집합이면 연결 시 사이클 발생
        if root_a == root_b:
            return False

        # 작은 집합을 큰 집합에 연결
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]

        return True


# 크루스칼 알고리즘
# edges의 각 항목: (시작 정점, 끝 정점, 가중치)
def kruskal(vertices, edges):
    disjoint_set = DisjointSet(vertices)

    sorted_edges = sorted(
        edges,
        key=lambda edge: edge[2]
    )

    selected = []
    total_weight = 0

    for start, end, weight in sorted_edges:
        # 서로 다른 집합일 때만 간선 선택
        if disjoint_set.union(start, end):
            selected.append((start, end, weight))
            total_weight += weight

            # 정점이 V개인 신장 트리의 간선은 V-1개
            if len(selected) == len(vertices) - 1:
                break

    # 연결되지 않은 그래프에는 전체 정점의 신장 트리가 없음
    if vertices and len(selected) != len(vertices) - 1:
        raise ValueError("그래프가 연결되어 있지 않습니다.")

    return selected, total_weight


if __name__ == "__main__":
    vertices = list("ABCDEFGHI")

    # 무방향 간선은 한 번씩만 작성
    edges = [
        ("A", "B", 35),
        ("A", "E", 247),
        ("B", "C", 126),
        ("B", "F", 150),
        ("C", "D", 117),
        ("C", "F", 162),
        ("C", "G", 220),
        ("E", "F", 82),
        ("E", "H", 98),
        ("F", "G", 154),
        ("F", "H", 120),
        ("G", "I", 106),
    ]

    selected, total_weight = kruskal(vertices, edges)

    print("===== 크루스칼 최소 신장 트리 =====")

    for start, end, weight in selected:
        print(f"{start} - {end}: {weight}")

    print()
    print("선택한 간선 수:", len(selected))
    print("총 가중치:", total_weight)