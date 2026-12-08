class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # составим префиксную и суффиксную сумму
        pref = [0] * len(nums)
        suff = [0] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                pref[0] = nums[i]
                continue
            pref[i] = pref[i - 1] + nums[i]
        
        for i in range(len(nums)):
            if i == 0:
                suff[0] = sum(nums)
                continue
            suff[i] = suff[i - 1] - nums[i - 1]

        # проходимся по массиву и находим минимум и его индекс
        min_aver_diff = 10**10
        ans = 0
        for i in range(len(nums)):
            if i == (len(nums) - 1):
                if abs(pref[i] // (i + 1)) < min_aver_diff:
                    min_aver_diff = abs(pref[i] // (i + 1))
                    ans = i
                continue
            if abs((pref[i] // (i + 1)) - (suff[i + 1] // (len(nums) - i-1))) < min_aver_diff: 
                min_aver_diff = abs( (pref[i] // (i + 1)) - (suff[i + 1] // (len(nums) - i - 1)) )
                ans = i
        return ans