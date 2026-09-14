class Solution:
    def reverseWords(self, s: str) -> str:
        cw = ""
        ss = ""
        for i in range(len(s)):
            if s[i] != " " :
                cw +=s[i]
            else :        
                ss +=cw[::-1] 
                ss +=" "            
                cw = ""
        ss +=cw[::-1] 
        return ss
