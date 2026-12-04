import sys
input = sys.stdin.readline
out = []

def repetitions(s):
    max_cnt = 1
    cnt = 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            cnt += 1
        else:
            max_cnt = max(max_cnt, cnt)
            cnt = 1
    max_cnt = max(max_cnt, cnt)
    return max_cnt

def main():
    s = input()
    ans = str(repetitions(s))
    sys.stdout.write(ans)

main()