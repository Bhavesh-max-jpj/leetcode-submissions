class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        dict={}
        for i,num in enumerate(nums):
            opp=target-num
            if opp in dict:
                return [dict[opp],i]
            dict[num]=i


        