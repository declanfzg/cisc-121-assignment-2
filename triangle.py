"""Triangle: return 1 if any three values form a triangle, else 0. O(N log N)."""


def solution(A):
    s = sorted(A)
    # after sorting, only adjacent triplets need checking
    for i in range(len(s) - 2):
        if s[i] + s[i + 1] > s[i + 2]:   # two smaller sides beat the largest
            return 1
    return 0
