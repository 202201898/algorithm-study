# 1. 선택 정렬
# 가장 큰 값을 찾아 정렬하지 않은 구간의 맨 뒤로 이동
def selection_sort(arr):
    n = len(arr)

    for last in range(n - 1, 0, -1):
        max_index = 0

        for i in range(1, last + 1):
            if arr[i] > arr[max_index]:
                max_index = i

        arr[last], arr[max_index] = arr[max_index], arr[last]

    return arr


# 2. 버블 정렬
# 이웃한 두 값을 비교하여 큰 값을 뒤로 이동
def bubble_sort(arr):
    n = len(arr)

    for last in range(n - 1, 0, -1):
        swapped = False

        for i in range(last):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True

        # 교환이 없으면 이미 정렬된 상태
        if not swapped:
            break

    return arr


# 3. 삽입 정렬
# 현재 값을 앞쪽의 정렬된 구간에서 알맞은 위치에 삽입
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# 4. 병합 정렬
# 리스트를 반으로 나누어 정렬한 뒤 병합
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged


# 5. 퀵 정렬
# 마지막 값을 피벗으로 선택하여 작은 값과 큰 값으로 분할
def quick_sort(arr):
    def partition(low, high):
        pivot = arr[high]
        i = low

        for j in range(low, high):
            if arr[j] <= pivot:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1

        arr[i], arr[high] = arr[high], arr[i]
        return i

    def sort(low, high):
        if low < high:
            pivot_index = partition(low, high)

            sort(low, pivot_index - 1)
            sort(pivot_index + 1, high)

    sort(0, len(arr) - 1)
    return arr


# 6. 힙 정렬
# 최대 힙을 만든 뒤 최댓값을 하나씩 맨 뒤로 이동
def heap_sort(arr):
    def heapify(size, root):
        while True:
            largest = root
            left = 2 * root + 1
            right = 2 * root + 2

            if left < size and arr[left] > arr[largest]:
                largest = left

            if right < size and arr[right] > arr[largest]:
                largest = right

            if largest == root:
                break

            arr[root], arr[largest] = arr[largest], arr[root]
            root = largest

    n = len(arr)

    # 마지막 부모 노드부터 최대 힙 구성
    for root in range(n // 2 - 1, -1, -1):
        heapify(n, root)

    # 루트의 최댓값을 뒤로 보내고 남은 구간을 다시 힙으로 구성
    for last in range(n - 1, 0, -1):
        arr[0], arr[last] = arr[last], arr[0]
        heapify(last, 0)

    return arr


if __name__ == "__main__":
    data = [7, 2, 9, 4, 3, 8, 6, 1, 5, 3]

    algorithms = [
        ("선택 정렬", selection_sort),
        ("버블 정렬", bubble_sort),
        ("삽입 정렬", insertion_sort),
        ("병합 정렬", merge_sort),
        ("퀵 정렬", quick_sort),
        ("힙 정렬", heap_sort),
    ]

    print("원본:", data)
    print()

    for name, function in algorithms:
        # 각 정렬에 원본의 복사본을 전달
        result = function(data[:])
        print(f"{name}: {result}")