
#завдання 9
n = 6

A=[]

for i in range(n):
    row = list(map(int, input(f"Рядок {i+1}: ").split()))
    while len(row) != n:
        print(f" Має бути {n} чисел! Введіть рядок ще раз.")
        row = list(map(int, input(f"Рядок {i+1}: ").split()))
    A.append(row)

print("початковий масив:")
for row in A:
    for val in row:
        print(f"{val:4}", end="")
    print()

B = [[A[n - j - 1][i] for j in range(n)] for i in range(n)]

print("\nмасив після повороту 90°:")
for row in B:
    for val in row:
        print(f"{val:4}", end="")
    print()