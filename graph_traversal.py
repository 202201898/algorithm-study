# 무방향 그래프의 인접 리스트 생성
def build_graph(vertices, edges):
    graph = {vertex: [] for vertex in vertices}

    for start, end in edges:
        graph[start].append(end)
        graph[end].append(start)

    # 번호가 작은 이웃부터 방문하도록 정렬
    for vertex in graph:
        graph[vertex].sort()

    return graph


# 1. DFS: 깊이 우선 탐색
# 한 방향으로 끝까지 탐색한 뒤 돌아옴
def dfs(graph, start):
    visited = set()
    order = []

    def visit(vertex):
        visited.add(vertex)
        order.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visit(neighbor)

    visit(start)
    return order


# 2. BFS: 너비 우선 탐색
# 시작 정점에서 가까운 정점부터 탐색
def bfs(graph, start):
    visited = {start}
    order = []

    queue = [start]
    front = 0

    while front < len(queue):
        vertex = queue[front]
        front += 1
        order.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                # 큐에 넣을 때 방문 표시하여 중복 삽입 방지
                visited.add(neighbor)
                queue.append(neighbor)

    return order


if __name__ == "__main__":
    vertices = [1, 2, 3, 4, 5, 6, 7]

    edges = [
        (1, 2),
        (1, 3),
        (2, 4),
        (2, 5),
        (3, 4),
        (3, 6),
        (4, 5),
        (4, 7),
        (5, 7),
        (6, 7),
    ]

    graph = build_graph(vertices, edges)

    print("===== 인접 리스트 =====")
    for vertex in graph:
        print(f"{vertex}: {graph[vertex]}")
    print()

    start = 1

    print("===== 그래프 탐색 =====")
    print("시작 정점:", start)
    print("DFS:", dfs(graph, start))
    print("BFS:", bfs(graph, start))