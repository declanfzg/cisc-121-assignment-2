"""MinAbsSumOfTwo: minimal |A[P] + A[Q]| for P <= Q. O(N log N)."""


def solution(A):
    s = sorted(A)
    left, right = 0, len(s) - 1
    best = abs(s[left] + s[right])
    while left <= right:                 # left == right: element with itself
        total = s[left] + s[right]
        best = min(best, abs(total))
        if total > 0:
            right -= 1                   # too big: use a smaller value
        elif total < 0:
            left += 1                    # too small: use a larger value
        else:
            return 0                     # can't beat zero
    return best
