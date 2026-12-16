class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        m = 0
        w = ""
        for c in s:
            while c in w:
                w = w[1:]
            w += c
            if len(w) > m:
                m = len(w)
        return m