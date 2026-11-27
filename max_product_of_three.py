"""MaxProductOfThree: largest product of three elements. O(N log N)."""


def solution(A):
    s = sorted(A)
    three_largest = s[-1] * s[-2] * s[-3]
    # two most negative values can make a large positive product
    two_smallest_and_largest = s[0] * s[1] * s[-1]
    return max(three_largest, two_smallest_and_largest)
