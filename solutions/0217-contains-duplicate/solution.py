class Solution(object):
    def containsDuplicate(self, nums):
        a=set()
        for i in range(len(nums)):
            if nums[i] in a:
                return True
            else :
                 a.add(nums[i])
        return False       
            
