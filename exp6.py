import sys


def matrix_chain_order(p):
    """
    Returns the minimum number of scalar multiplications
    required to multiply the given chain of matrices.

    p: List of matrix dimensions
       If matrices are:
       A1 = p0 × p1
       A2 = p1 × p2
       ...
    """

    n = len(p) - 1

    # Cost table
    m = [[0] * n for _ in range(n)]

    # Split table
    s = [[0] * n for _ in range(n)]

    # Chain length
    for L in range(2, n + 1):

        for i in range(n - L + 1):

            j = i + L - 1

            m[i][j] = sys.maxsize

            for k in range(i, j):

                cost = (
                    m[i][k]
                    + m[k + 1][j]
                    + p[i] * p[k + 1] * p[j + 1]
                )

                if cost < m[i][j]:
                    m[i][j] = cost
                    s[i][j] = k

    return m, s


def print_optimal_parenthesis(s, i, j):
    if i == j:
        print(f"A{i + 1}", end="")
        return

    print("(", end="")
    print_optimal_parenthesis(s, i, s[i][j])
    print_optimal_parenthesis(s, s[i][j] + 1, j)
    print(")", end="")


# ---------------- Main Program ---------------- #

# Matrix dimensions
p = [30, 35, 15, 5, 10, 20, 25]

m, s = matrix_chain_order(p)

n = len(p) - 1

print("Minimum number of scalar multiplications:")
print(m[0][n - 1])

print("\nOptimal Parenthesization:")
print_optimal_parenthesis(s, 0, n - 1)

print()