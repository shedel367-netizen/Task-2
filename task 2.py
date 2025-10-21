import math

x1, x2, hx = 0, 2, 0.4
y1, y2, hy = 0, 3, 0.1

kx = int((x2 - x1) / hx) + 1
ky = int((y2 - y1) / hy) + 1

M = []

print("%8s" % "y/x", end="")
x = x1
for i in range(kx):
    print("%10.2f" % x, end="")
    x += hx
print()

y = y1
for i in range(ky):
    print("%8.2f" % y, end="")
    x = x1
    row = []
    for j in range(kx):
        u = math.sqrt((1 - x) ** 2 + (2 - y) ** 2)
        print("%10.3f" % u, end="")
        row.append(u)
        x += hx
    print()
    M.append(row)
    y += hy


min_val = M[0][0]
max_val = M[0][0]
s = 0

for i in range(ky):
    for j in range(kx):
        s += M[i][j]
        if M[i][j] < min_val:
            min_val = M[i][j]
        if M[i][j] > max_val:
            max_val = M[i][j]

avg_val = s / (kx * ky)

print("\nРЕЗУЛЬТАТИ:")
print(f"Мінімум = {min_val:8.3f}")
print(f"Максимум = {max_val:8.3f}")
print(f"Середнє = {avg_val:8.3f}")