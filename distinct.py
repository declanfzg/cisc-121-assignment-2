"""Distinct: count distinct values in A (sort, count changes). O(N log N)."""


def solution(A):
    if len(A) == 0:              # empty array has no distinct values
        return 0
    s = sorted(A)                # equal values become neighbours
    count = 1                    # first element is always new
    for i in range(1, len(s)):
        if s[i] != s[i - 1]:     # value changed -> new distinct value
            count += 1
    return count
