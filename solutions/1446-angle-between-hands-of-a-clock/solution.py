class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:            
       s = (11/2*minutes - 30*hour)    
       s=abs(s)     
       if s >180 :
          s= 360 - s
       return abs(s)
