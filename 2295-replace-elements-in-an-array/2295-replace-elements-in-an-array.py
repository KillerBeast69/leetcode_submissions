class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hashmap = {number: index for index, number in enumerate(nums)}

        for pre, suc in operations:

            ind = hashmap[pre]
            nums[ind] = suc
            del hashmap[pre]
            hashmap[suc] = ind

        return nums