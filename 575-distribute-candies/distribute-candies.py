class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        n = len(candyType) // 2

        s = set(candyType)

        if len(s) < n:
            return len(s)
        else:
            return n
        