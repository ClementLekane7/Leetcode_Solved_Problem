class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
            pref = [1] * len(nums)
            prec = 1
            after = 1
            for i in range(len(nums)):
                pref[i] = prec
                actu = nums[i]
                prec *= actu
            for i in range(len(nums) - 1,-1, - 1):
                actu = nums[i]
                nums[i] = pref[i] * after
                after = after * actu
            return nums
            
