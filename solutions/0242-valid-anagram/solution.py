class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a=[]
        b=[]
        a=sorted(s)
        b=sorted(t)
        j=0
        if len(a)==len(b):
          for i in range(len(a)):               
                   if a[i]!=b[j]:
                       return False 
                   elif a[i]==b[j] :
                           j+=1                         
                   else :
                       return False 
          return True 
        return False 
                                   
               
