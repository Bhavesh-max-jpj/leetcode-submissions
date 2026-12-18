class Solution(object):
    def rotate(self, nums, k):
        n=len(nums)
        if n<=1:
            return nums
        temp=[0]*n
        k%=n
        for i in range(n):
            temp[i]=nums[i-k]
        nums[:]=temp
        
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        