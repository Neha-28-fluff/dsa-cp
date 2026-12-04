import sys

input = sys.stdin.readline


def gray_code(n):
    ans = []

    for i in range(1 << n):
        gray = i ^ (i >> 1)
        ans.append(gen_binary(gray, n))

    return ans


def gen_binary(num, n):
    binary = bin(num)[2:]

    while len(binary) < n:
        binary = "0" + binary

    return binary


def main():
    n = int(input())

    ans = gray_code(n)

    op = []

    for i in ans:
        op.append(i + '\n')

    sys.stdout.writelines(op)


main()