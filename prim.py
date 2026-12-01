# 무방향 가중치 그래프의 인접 리스트 생성
def build_graph(vertices, edges):
    graph = {vertex: [] for vertex in vertices}

    for start, end, weight in edges:
        graph[start].append((end, weight))
        graph[end].append((start, weight))

    return graph


# 프림 알고리즘
def prim(graph, start):
    visited = set()

    # 각 정점을 현재 트리에 연결하는 최소 비용
    cost = {vertex: float("inf") for vertex in graph}

    # 각 정점을 연결할 이전 정점
    parent = {vertex: None for vertex in graph}

    cost[start] = 0

    selected = []
    total_weight = 0

    while len(visited) < len(graph):
        current = None
        min_cost = float("inf")

        # 방문하지 않은 정점 중 연결 비용이 가장 작은 정점 선택
        for vertex in graph:
            if vertex not in visited and cost[vertex] < min_cost:
                current = vertex
                min_cost = cost[vertex]

        if current is None:
            raise ValueError("그래프가 연결되어 있지 않습니다.")

        visited.add(current)

        # 시작 정점을 제외하고 선택한 간선 기록
        if parent[current] is not None:
            selected.append(
                (parent[current], current, cost[current])
            )
            total_weight += cost[current]

        # 새 정점을 통해 더 저렴하게 연결할 수 있는지 확인
        for neighbor, weight in graph[current]:
            if neighbor not in visited and weight < cost[neighbor]:
                cost[neighbor] = weight
                parent[neighbor] = current

    return selected, total_weight


if __name__ == "__main__":
    vertices = list("ABCDEFGHI")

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

    graph = build_graph(vertices, edges)
    start = "B"

    selected, total_weight = prim(graph, start)

    print("===== 프림 최소 신장 트리 =====")
    print("시작 정점:", start)

    for source, target, weight in selected:
        print(f"{source} - {target}: {weight}")

    print()
    print("선택한 간선 수:", len(selected))
    print("총 가중치:", total_weight)