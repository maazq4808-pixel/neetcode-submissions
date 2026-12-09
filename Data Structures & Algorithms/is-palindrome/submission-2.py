class Solution:
    def isPalindrome(self, s: str) -> bool:
        seqs = [c for c in s.lower() if c.isalnum()]
        seq = "".join(seqs)
        return seq == seq[::-1]