from math import floor


def main():
    X = 3
    Y = 3
    X2 = 4
    Y2 = 4

    I = [
        [10, 50, 100],
        [250, 255, 150],
        [100, 100, 100],
    ]
    J = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    s_x = X2 / X
    s_y = Y2 / Y
    for xc in range(Y2):
        for yc in range(X2):
            x = (xc + 0.5) / s_x - 0.5
            y = (yc + 0.5) / s_y - 0.5
            i = floor(x)
            j = floor(y)
            a = x - i
            b = y - j

            i0 = max(0, min(i, Y - 1))
            i1 = max(0, min(i + 1, Y - 1))
            j0 = max(0, min(j, X - 1))
            j1 = max(0, min(j + 1, X - 1))
            J[xc][yc] = (
                (1 - b) * ((1 - a) * I[i0][j0] + a * I[i1][j0])
                + b * ((1 - a) * I[i0][j1] + a * I[i1][j1])
            )

    for i in range(Y2):
        for j in range(X2):
            if J[i][j] < 0:
                J[i][j] = 0
            if J[i][j] > 255:
                J[i][j] = 255
            print(f" {J[i][j]:g} ", end="")
        print()

main()