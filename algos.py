import time
import random
def zeros(n):
    return [[0]*n for _ in range(n)]

def iterative(A, B):
    n = len(A)
    C = zeros(n)
    for i in range(n):
        for j in range(n):
            s = 0
            for k in range(n):
                s += A[i][k] * B[k][j]
            C[i][j] = s
    return C

def add(A, B):
    return [[a+b for a, b in zip(r, s)] for r, s in zip(A, B)]

def sub(A, B):
    return [[a-b for a, b in zip(r, s)] for r, s in zip(A, B)]

def split(M):
    m = len(M) // 2
    a = [r[:m] for r in M[:m]]
    b = [r[m:] for r in M[:m]]
    c = [r[:m] for r in M[m:]]
    d = [r[m:] for r in M[m:]]
    return a, b, c, d

def join(c11, c12, c21, c22):
    atas = [x + y for x, y in zip(c11, c12)]
    bawah = [x + y for x, y in zip(c21, c22)]
    return atas + bawah

def strassen(A, B):
    if len(A) == 1:
        return [[A[0][0] * B[0][0]]]
    a, b, c, d = split(A)
    e, f, g, h = split(B)
    
    p1 = strassen(a, sub(f, h))
    p2 = strassen(add(a, b), h)
    p3 = strassen(add(c, d), e)
    p4 = strassen(d, sub(g, e))
    p5 = strassen(add(a, d), add(e, h))
    p6 = strassen(sub(b, d), add(g, h))
    p7 = strassen(sub(a, c), add(e, f))
    c11 = add(sub(add(p5, p4), p2), p6)
    c12 = add(p1, p2)
    c21 = add(p3, p4)
    c22 = sub(sub(add(p1, p5), p3), p7)
    return join(c11, c12, c21, c22)

def random_matrix(n):
    return [[random.randint(0, 1) for _ in range(n)] for _ in range(n)]

def ukur_waktu(fungsi, A, B):
    mulai = time.perf_counter()
    fungsi(A, B)
    return time.perf_counter() - mulai

def benchmark(ukuran):
    hasil = []
    for n in ukuran:
        A = random_matrix(n)
        B = random_matrix(n)
        t_iter = ukur_waktu(iterative, A, B)
        t_stra = ukur_waktu(strassen, A, B)
        hasil.append((n, t_iter, t_stra))
    return hasil