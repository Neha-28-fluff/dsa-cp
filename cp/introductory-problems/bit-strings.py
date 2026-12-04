import sys
input = sys.stdin.readline

def bit_strings(n):
    val = 1 << n
    return val % (10**9+7)

if __name__ == "__main__":
    n = int(input())
    print(bit_strings(n))


