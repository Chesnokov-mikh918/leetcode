class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        pref = [2] * n
        suff = [2] * n

        pref[0] = 1
        suff[n - 1] = 1

        # строим pref
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                pref[i] = pref[i - 1] + 1

        # строим suff
        for i in range(n - 3, -1, -1):
            if nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                suff[i] = suff[i + 1] + 1

        max_len = max(suff[1] + 1, pref[n - 2] + 1)
        for i in range(1, n - 1):
            # не соединяем части, а пробуем взять по 1 элементу доп
            max_len = max(max_len, suff[i + 1] + 1, pref[i - 1] + 1)

            # пытаемся соединить
            diff = nums[i + 1] - nums[i - 1]

            if diff % 2 != 0:
                continue

            d = diff // 2

            left = 1
            right = 1

            if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                left = pref[i - 1]

            if i < n - 2 and nums[i + 2] - nums[i + 1] == d:
                right = suff[i + 1]

            max_len = max(max_len, left + right + 1)

        return max_len
            