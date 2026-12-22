class Solution(object):
    def majorityElement(self, nums):
        n=len(nums)
        threshold=n/2
        hashmap={}
        for num in nums:
            if num in hashmap:
                hashmap[num]+=1
                if hashmap[num]>threshold:
                    return num
            else:
                hashmap[num]=1
                if hashmap[num]>threshold:
                    return num
        return -1
        """
        :type nums: List[int]
        :rtype: int
        """
        