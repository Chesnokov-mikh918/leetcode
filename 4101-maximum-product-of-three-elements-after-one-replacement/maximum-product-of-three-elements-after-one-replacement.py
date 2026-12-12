class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # найдем максимальное произведение 2 различных чисел и к ним потом припишем 10^5
        first = 0
        for i in range(len(nums)):
            if abs(first) < abs(nums[i]):
                first = nums[i]

        nums.remove(first)

        second = 0
        for i in range(len(nums)):
            if abs(second) < abs(nums[i]):
                second = nums[i]

        if first * second  < 0:
            return first * second * (-10**5)
        return first * second * 10**5
        