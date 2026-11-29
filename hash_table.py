# 1. 체이닝 방식
# 같은 해시값을 가진 데이터를 하나의 버킷에 저장
class ChainingHashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash(self, key):
        return key % self.size

    def insert(self, key, value):
        index = self.hash(key)
        bucket = self.table[index]

        # 이미 있는 키라면 값 수정
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))

    def search(self, key):
        index = self.hash(key)

        for saved_key, value in self.table[index]:
            if saved_key == key:
                return value

        return None

    def delete(self, key):
        index = self.hash(key)
        bucket = self.table[index]

        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket.pop(i)
                return True

        return False

    def display(self):
        for index, bucket in enumerate(self.table):
            print(f"{index}: {bucket}")


# 2. 선형 조사 방식
# 충돌하면 다음 칸부터 빈자리를 탐색
class LinearProbingHashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

        # 삭제한 자리와 처음부터 비어 있던 자리를 구별
        self.deleted = object()

    def hash(self, key):
        return key % self.size

    def insert(self, key, value):
        start = self.hash(key)
        first_deleted = None

        for step in range(self.size):
            index = (start + step) % self.size
            entry = self.table[index]

            if entry is self.deleted:
                if first_deleted is None:
                    first_deleted = index

            elif entry is None:
                if first_deleted is not None:
                    index = first_deleted

                self.table[index] = (key, value)
                return

            elif entry[0] == key:
                self.table[index] = (key, value)
                return

        # 빈칸은 없어도 삭제된 자리는 재사용 가능
        if first_deleted is not None:
            self.table[first_deleted] = (key, value)
            return

        raise OverflowError("해시 테이블이 가득 찼습니다.")

    def search(self, key):
        start = self.hash(key)

        for step in range(self.size):
            index = (start + step) % self.size
            entry = self.table[index]

            # 처음부터 비어 있던 칸이면 검색 종료
            if entry is None:
                return None

            if entry is self.deleted:
                continue

            if entry[0] == key:
                return entry[1]

        return None

    def delete(self, key):
        start = self.hash(key)

        for step in range(self.size):
            index = (start + step) % self.size
            entry = self.table[index]

            if entry is None:
                return False

            if entry is self.deleted:
                continue

            if entry[0] == key:
                self.table[index] = self.deleted
                return True

        return False

    def display(self):
        for index, entry in enumerate(self.table):
            if entry is self.deleted:
                print(f"{index}: 삭제됨")
            else:
                print(f"{index}: {entry}")


if __name__ == "__main__":
    # 모두 7로 나눈 나머지가 3이므로 충돌 발생
    data = [
        (10, "A"),
        (17, "B"),
        (24, "C"),
    ]

    tables = [
        ("체이닝", ChainingHashTable(7)),
        ("선형 조사", LinearProbingHashTable(7)),
    ]

    for name, table in tables:
        print(f"===== {name} =====")

        for key, value in data:
            table.insert(key, value)

        table.display()
        print("17 검색:", table.search(17))

        table.delete(17)
        print("17 삭제 후 검색:", table.search(17))

        # 중간 데이터를 삭제해도 뒤쪽 데이터가 검색되는지 확인
        print("24 검색:", table.search(24))

        # 기존 키의 값 수정
        table.insert(24, "수정된 C")
        print("24 수정 후 검색:", table.search(24))
        print()