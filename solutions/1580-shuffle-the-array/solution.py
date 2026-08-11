class Solution(object):
    def shuffle(self, nums, n):
      j=n
      out =[]
      
      for i in range(n):
          out.append(nums[i])   
          out.append(nums[j])
          j+=1       
      return out
