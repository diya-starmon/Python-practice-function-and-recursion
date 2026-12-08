calls = 0


def fib(n):
    global calls
    calls += 1
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)

fib_numbers = []
for i in range(8):
    fib_numbers.append(fib(i))
print(fib_numbers)

calls = 0
ans = fib(4)
print(f"fib(4) = {ans} using {calls} calls")