class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        counts = []
        c=0
        for i in range(len(nums)):
             for j in range(len(nums)):
                  if nums[i]>nums[j]:
                       c+=1
             counts.append(c)
             c=0
        return counts
                   
                
