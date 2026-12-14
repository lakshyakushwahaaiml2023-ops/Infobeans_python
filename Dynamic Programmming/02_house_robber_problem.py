def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def loot(index):
            if index >= len(nums): return 0
            pick = nums[index] + loot(index + 2)
            skip = loot(index + 1)
            return max(pick, skip)
        
        return loot(0)
