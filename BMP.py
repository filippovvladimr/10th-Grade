import sys


def write_vertical(answer, n, m, k):
    for i in range(n):
        color = int(255.0 * (n - 1 - i) / (n - 1)) if n > 1 else 255
        for j in range(m):
            answer.write(bytes((color, color, color)))  # B, G, R

        for p in range(3 * m, k):
            answer.write(b"\x00")


def write_diagonal(answer, n, m, k):
    for i in range(n):
        dy = (n - 1 - i) / (n - 1) if n > 1 else 0.0
        for j in range(m):
            dx = j / (m - 1) if m > 1 else 0.0
            t = (dx + dy) / 2.0
            color = int(255.0 * (1.0 - t))
            answer.write(bytes((color, color, color)))  # B, G, R

        for p in range(3 * m, k):
            answer.write(b"\x00")


def main():

    dimensions = input().split()
    while len(dimensions) < 2:
        dimensions.extend(input().split())
    n = int(dimensions[0])
    m = int(dimensions[1])

    k = ((3 * m + 3) // 4) * 4
    size = k * n
    f_size = 54 + size

    with open("result.bmp", "wb") as answer:
        header = bytearray(54)
        header[0] = ord("B")
        header[1] = ord("M")
        header[2] = f_size & 0xFF
        header[3] = (f_size >> 8) & 0xFF
        header[4] = (f_size >> 16) & 0xFF
        header[5] = (f_size >> 24) & 0xFF
        header[10] = 54
        header[14] = 40
        header[18] = m & 0xFF
        header[19] = (m >> 8) & 0xFF
        header[20] = (m >> 16) & 0xFF
        header[21] = (m >> 24) & 0xFF
        header[22] = n & 0xFF
        header[23] = (n >> 8) & 0xFF
        header[24] = (n >> 16) & 0xFF
        header[25] = (n >> 24) & 0xFF
        header[26] = 1
        header[28] = 24
        answer.write(header)

        if sys.argv[1] == "vertical":
            write_vertical(answer, n, m, k)
        else:
            write_diagonal(answer, n, m, k)


main()
