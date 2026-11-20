# 1. 단순 재귀 방식: O(2^n)
def fib(n):
    if n <= 1:
        return n

    return fib(n - 1) + fib(n - 2)


# 2. 반복문 방식: Θ(n)
def iter_fib(n):
    a, b = 0, 1

    for _ in range(n):
        a, b = b, a + b

    return a


# 3. 분할 정복 방식: Θ(log n)
def log_fib(n):
    # F(n), F(n+1)을 함께 반환
    def calculate(n):
        if n == 0:
            return 0, 1

        a, b = calculate(n // 2)

        # a = F(k), b = F(k+1)
        c = a * (2 * b - a)   # F(2k)
        d = a * a + b * b     # F(2k+1)

        if n % 2 == 0:
            return c, d
        else:
            return d, c + d

    return calculate(n)[0]


if __name__ == "__main__":
    n = 40

    print("FIB iterative version")
    print(iter_fib(n))

    print("FIB recursive version O(log n)")
    print(log_fib(n))

    print("FIB recursive version")
    print(fib(n))  # 단순 재귀라 결과가 나오기까지 오래 걸릴 수 있음