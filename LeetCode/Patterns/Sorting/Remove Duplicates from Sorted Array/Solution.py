class Solution(object):
    def removeDuplicates(self, nums):
        unique=float('-inf')
        partition=0
        n=len(nums)
        for i in range(n):
            if nums[i]!=unique:
                nums[partition]=nums[i]
                partition+=1
                unique=nums[i]
        return partition
        """
        :type nums: List[int]
        :rtype: int
        """
        