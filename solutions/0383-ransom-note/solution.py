class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        from collections import Counter
        Counter(ransomNote)
        Counter(magazine)
        if Counter(ransomNote)<=Counter(magazine):
            return True 
        return False 
