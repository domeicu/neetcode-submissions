class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for w in strs:
            s += str(len(w)) + '#' + w
        return s

    def decode(self, s: str) -> List[str]:
        strs = []
        i = 0
        while i < len(s):
            count = ''
            while s[i] != '#':
                print(s[i])
                count += s[i]
                i += 1
            count = int(count)
            i += 1
            w = ''
            for j in range(count):
                print(s[i])
                w += s[i]
                i += 1
            strs.append(w)
        return strs
