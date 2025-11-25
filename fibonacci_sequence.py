# def fibonacci_10():
#     fib = [0, 1]
#     for _ in range(8):
#         fib.append(fib[-1] + fib[-2])
#     return fib


# print(fibonacci_10())

def fibonacci_n(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    fib = [0, 1]
    for _ in range(n - 2):
        fib.append(fib[-1] + fib[-2])
    return fib


print(fibonacci_n(100))
