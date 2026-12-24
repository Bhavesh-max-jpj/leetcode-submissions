class Solution(object):
    def rearrangeArray(self, nums):
        n=len(nums)
        temp=[0]*n
        pos=0
        neg=1
        for i in range(n):
            if nums[i]>0:
                temp[pos]=nums[i]
                pos+=2
            else:
                temp[neg]=nums[i]
                neg+=2
        return temp
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        