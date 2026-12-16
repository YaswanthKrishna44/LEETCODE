from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        
        # pref[i]: longest non-decreasing subarray ending at i
        pref = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                pref[i] = pref[i - 1] + 1
                
        # suff[i]: longest non-decreasing subarray starting at i
        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1
                
        # Baseline: no replacement needed
        ans = max(pref)
        
        # Edge replacements: index 0 and index n - 1
        ans = max(ans, 1 + suff[1], pref[n - 2] + 1)
        
        # Middle replacements: index 1 to n - 2
        for i in range(1, n - 1):
            # Extend left only or right only
            ans = max(ans, pref[i - 1] + 1, suff[i + 1] + 1)
            
            # Bridge left and right if valid
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pref[i - 1] + 1 + suff[i + 1])
                
        return ans
        