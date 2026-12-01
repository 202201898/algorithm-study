# 무방향 가중치 그래프의 인접 리스트 생성
def build_graph(vertices, edges):
    graph = {vertex: [] for vertex in vertices}

    for start, end, weight in edges:
        if weight < 0:
            raise ValueError("간선 가중치는 0 이상이어야 합니다.")

        graph[start].append((end, weight))
        graph[end].append((start, weight))

    return graph


# 다익스트라 알고리즘
def dijkstra(graph, start):
    if start not in graph:
        raise ValueError("시작 정점이 그래프에 없습니다.")

    visited = set()

    # 시작 정점에서 각 정점까지의 최단 거리
    distance = {
        vertex: float("inf")
        for vertex in graph
    }

    # 최단 경로에서 각 정점의 이전 정점
    previous = {
        vertex: None
        for vertex in graph
    }

    distance[start] = 0

    while len(visited) < len(graph):
        current = None
        min_distance = float("inf")

        # 방문하지 않은 정점 중 거리가 가장 짧은 정점 선택
        for vertex in graph:
            if (
                vertex not in visited
                and distance[vertex] < min_distance
            ):
                current = vertex
                min_distance = distance[vertex]

        # 남은 정점에 도달할 수 없으면 종료
        if current is None:
            break

        visited.add(current)

        # 현재 정점을 거쳐 가는 경로 확인
        for neighbor, weight in graph[current]:
            if neighbor in visited:
                continue

            new_distance = distance[current] + weight

            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                previous[neighbor] = current

    return distance, previous


# 이전 정점 정보를 따라 실제 경로 복원
def restore_path(previous, start, target):
    path = []
    current = target

    while current is not None:
        path.append(current)

        if current == start:
            path.reverse()
            return path

        current = previous[current]

    # 시작 정점까지 이어지지 않으면 도달 불가능
    return []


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

    distance, previous = dijkstra(graph, start)

    print("===== 다익스트라 최단 경로 =====")
    print("시작 정점:", start)
    print()

    for target in vertices:
        path = restore_path(previous, start, target)

        if not path:
            print(f"{target}: 도달 불가능")
        else:
            print(
                f"{target}: 거리 {distance[target]}, "
                f"경로 {' -> '.join(path)}"
            )