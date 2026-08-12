class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        temp=0
        for i in range(len(nums)):
            j=i
            if nums[i]==0:
                while j != len(nums) and nums[j]==0:
                    j+=1
                if j < len(nums):   
                    temp=nums[i]
                    nums[i]=nums[j]
                    nums[j] = temp
                
              
