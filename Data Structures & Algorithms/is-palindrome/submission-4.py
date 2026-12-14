class Solution:
    def rec(self, s: str) -> bool:
        if s == "":
            return True
        if s[0] != s[-1]:
            print(s)
        return s[0] == s[-1] and self.rec(s[1:-1])

    def isPalindrome(self, s: str) -> bool:
        s = s.lower().replace(' ', '').replace('?', '').replace('.', '').replace(',', '').replace("'", '').replace(':', '').replace('!', '').replace(']', '')
        return self.rec(s)