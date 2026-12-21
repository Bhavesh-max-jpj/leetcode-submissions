class Solution(object):
    def missingNumber(self, nums):
        n = len(nums)
 
        # Every number from 0 through n is a possible missing value.
        for candidate in range(n + 1):
            found = False
 
            # Search for the current candidate and stop once it is found.
            for value in nums:
                # A match confirms that the candidate is present.
                if value == candidate:
                    found = True
                    break
 
            # The first absent candidate is the unique missing number.
            if not found:
                return candidate
 
        return -1
      
        """
        :type nums: List[int]
        :rtype: int
        """
        