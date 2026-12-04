import sys
input = sys.stdin.readline
out = []

def weird_algorithm(n):
    out.append(str(n))
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = n * 3 + 1
        out.append(str(n))
    return out

def main():
    n = int(input())
    ans = weird_algorithm(n)
    sys.stdout.write(' '.join(ans))

main()