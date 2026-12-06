class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = [c.lower() for c in s if c.isalnum()]
        ss = "".join(chars)
        return ss == ss[::-1]