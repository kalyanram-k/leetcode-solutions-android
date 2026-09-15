class Solution:
    def strStr(self, haystack: str, needle: str) -> int:

        for i in range(len(haystack) - len(needle) + 1):
            count = ""

            for j in range(len(needle)):
                if haystack[i + j] == needle[j]:
                    count += haystack[i + j]
                else:
                    break

            if count == needle:
                return i

        return -1
