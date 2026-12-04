import sys
input = sys.stdin.readline

def increasing_array(n, arr):
    cnt = 0
    for i in range(1, n):
        if arr[i-1] > arr[i]:
            cnt += arr[i-1] - arr[i]
            arr[i] = arr[i-1]
    return cnt

def main():
    n = int(input())
    arr = list(map(int, input().split()))
    ans = str(increasing_array(n, arr))
    sys.stdout.write(ans)

main()