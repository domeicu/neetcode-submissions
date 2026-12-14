class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1]
        pos = [1]

        for i in range(1, len(nums)):
            pre.append(nums[i - 1] * pre[i - 1])
            pos.append(nums[-i] * pos[i - 1])

        res = []
        for i in range(len(nums)):
            res.append(pre[i] * pos[-i-1])

        return res