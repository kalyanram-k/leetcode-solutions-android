class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()

        clean = ""

        for i in range(len(s)):
            if s[i].isalnum():
                clean = clean + s[i]

        i = 0
        j = len(clean) - 1

        while i < j:
            if clean[i] != clean[j]:
                return False

            i += 1
            j -= 1

        return True
