"""AbsDistinct: count distinct absolute values in a sorted array. O(N)."""


def solution(A):
    left, right = 0, len(A) - 1
    count = 0
    while left <= right:
        # largest remaining absolute value is at one of the ends
        current = max(abs(A[left]), abs(A[right]))
        count += 1
        # skip every copy of it on both sides
        while left <= right and abs(A[left]) == current:
            left += 1
        while left <= right and abs(A[right]) == current:
            right -= 1
    return count
