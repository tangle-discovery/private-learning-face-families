"""Independent unipotent-path matrix supplement; no formal-polynomial code."""
import json


def matmul(a, b, prime):
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(i, j + 1)) % prime
             if i <= j else 0 for j in range(n)] for i in range(n)]


def inverse(a, prime):
    n = len(a)
    out = [[int(i == j) for j in range(n)] for i in range(n)]
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            out[i][j] = -sum(a[i][k] * out[k][j]
                             for k in range(i + 1, j + 1)) % prime
    return out


def bracket(a, b, prime):
    return matmul(matmul(matmul(a, b, prime), inverse(a, prime), prime),
                  inverse(b, prime), prime)


def evaluate(k, colors, prime):
    n = len(colors) + 1
    mats = []
    for color in (0, 1):
        a = [[int(i == j) for j in range(n)] for i in range(n)]
        for i, x in enumerate(colors):
            if x == color:
                a[i][i + 1] = 1
        mats.append(a)
    a, b = mats
    w = bracket(a, b, prime)
    for _ in range(k):
        # This uses [w,[a,w]], rather than the word program's conjugate form.
        w = bracket(w, bracket(a, w, prime), prime)
    entries = [(i, j, (w[i][j] - int(i == j)) % prime)
               for i in range(n) for j in range(i, n)
               if (w[i][j] - int(i == j)) % prime]
    coefficient = 1 if k == 0 else prime - 1
    assert entries == [(0, n - 1, coefficient)], entries
    return coefficient


def main():
    cases = []
    colors = [0, 1]
    for k in range(4):
        values = {str(p): evaluate(k, colors, p) for p in (2, 3, 5, 401)}
        cases.append({"k": k, "degree": len(colors), "leading_word": colors,
                      "matrix_coefficients": values})
        colors = [0] + colors + colors
    print(json.dumps({"cases": cases}, sort_keys=True))


if __name__ == "__main__":
    main()

