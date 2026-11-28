def mult(a, b):
    c = [[0] * len(b[0]) for i in range(len(a))]
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                c[i][j] += a[i][k] * b[k][j]
    return c


def add(a, b):
    n = len(a)
    return [[a[i][j] + b[i][j] for j in range(n)] for i in range(n)]


def sub(a, b):
    n = len(a)
    return [[a[i][j] - b[i][j] for j in range(n)] for i in range(n)]


def split(a):
    m = len(a) // 2
    a11 = [row[:m] for row in a[:m]]
    a12 = [row[m:] for row in a[:m]]
    a21 = [row[:m] for row in a[m:]]
    a22 = [row[m:] for row in a[m:]]
    return a11, a12, a21, a22


def merge(c11, c12, c21, c22):
    m = len(c11)
    top = [c11[i] + c12[i] for i in range(m)]
    bottom = [c21[i] + c22[i] for i in range(m)]
    return top + bottom


def block_mult(a, b):
    if len(a) <= 2:
        return mult(a, b)

    a11, a12, a21, a22 = split(a)
    b11, b12, b21, b22 = split(b)

    c11 = add(block_mult(a11, b11), block_mult(a12, b21))
    c12 = add(block_mult(a11, b12), block_mult(a12, b22))
    c21 = add(block_mult(a21, b11), block_mult(a22, b21))
    c22 = add(block_mult(a21, b12), block_mult(a22, b22))
    return merge(c11, c12, c21, c22)


def strassen(a, b):
    if len(a) == 1:
        return [[a[0][0] * b[0][0]]]

    a11, a12, a21, a22 = split(a)
    b11, b12, b21, b22 = split(b)

    m1 = strassen(add(a11, a22), add(b11, b22))
    m2 = strassen(add(a21, a22), b11)
    m3 = strassen(a11, sub(b12, b22))
    m4 = strassen(a22, sub(b21, b11))
    m5 = strassen(add(a11, a12), b22)
    m6 = strassen(sub(a21, a11), add(b11, b12))
    m7 = strassen(sub(a12, a22), add(b21, b22))

    c11 = add(sub(add(m1, m4), m5), m7)
    c12 = add(m3, m5)
    c21 = add(m2, m4)
    c22 = add(add(sub(m1, m2), m3), m6)
    return merge(c11, c12, c21, c22)


def pad(a, n):
    b = [[0] * n for i in range(n)]
    for i in range(len(a)):
        for j in range(len(a[0])):
            b[i][j] = a[i][j]
    return b


def read_matrix(r, c):
    a = []
    for i in range(r):
        row = input().split()
        if len(row) != c:
            raise ValueError(f"{c} numbers.")
        try:
            a.append(list(map(int, row)))
        except ValueError:
            a.append(list(map(float, row)))
    return a


def print_matrix(a, r, c):
    for row in a[:r]:
        print(*row[:c])

r1, c1 = map(int, input("A size: ").split())
r2, c2 = map(int, input("B size: ").split())
if min(r1, c1, r2, c2) < 1:
    raise ValueError("Positive nums!")
if c1 != r2:
    raise ValueError("!A~=B")

print("Enter A rows: ")
a = read_matrix(r1, c1)
print("Enter B rows: ")
b = read_matrix(r2, c2)

print("\n1. Standard:")
print_matrix(mult(a, b), r1, c2)

n = 1
while n < max(r1, c1, r2, c2):
    n *= 2
a = pad(a, n)
b = pad(b, n)

print("\n2. Blocks:")
print_matrix(block_mult(a, b), r1, c2)

print("\n3. Strassen:")
print_matrix(strassen(a, b), r1, c2)
