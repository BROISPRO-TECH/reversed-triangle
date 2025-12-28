n = 5
for i in range(n, 0, -2):
    spaces = (n - i) // 2
    print(" " * spaces + "*" * i)