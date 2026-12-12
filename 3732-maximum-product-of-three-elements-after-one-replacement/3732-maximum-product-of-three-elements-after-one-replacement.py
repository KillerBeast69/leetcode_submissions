class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        sortedabs = sorted(abs(x) for x in nums)

        return 10 ** 5 * sortedabs[-1] * sortedabs[-2]