import sys
input = sys.stdin.readline

def missing_num(n, arr):
    total_sum = (n) * (n+1) // 2
    s = sum(arr)
    return total_sum - s

def main():
    n = int(input())
    arr = list(map(int, input().split()))
    ans = missing_num(n, arr)
    print(ans)

main()