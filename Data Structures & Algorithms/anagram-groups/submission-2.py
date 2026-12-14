class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lists = {}
        for s in strs:
            k = ''.join(sorted(s))
            l = lists.get(k, [])
            l.append(s)
            lists[k] = l
        return list(lists.values())