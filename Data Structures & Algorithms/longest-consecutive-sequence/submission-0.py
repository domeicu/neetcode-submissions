class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        s = set(nums)
        for num in nums:
            if not num - 1 in s:
                l = 1
                x = num + 1
                while x in s:
                    l += 1
                    x += 1
                if l > longest:
                    longest = l
        return longest