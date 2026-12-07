class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = [c for c in s.lower() if c.isalnum()]
        ss = "".join(chars)
        return ss == ss[::-1]