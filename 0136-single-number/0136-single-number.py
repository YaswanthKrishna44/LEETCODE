class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        n=len(nums)
        nums.sort()
        if n==1:
            return nums[0]
        res=0
        for num in nums:
            res^=num
        return res