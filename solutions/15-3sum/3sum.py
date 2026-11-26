class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        triplets = []
        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            target = -nums[i]
            j = i + 1
            k = len(nums)-1
            while j < k:
                if j > i+1 and nums[j] == nums[j-1]:
                    j+=1
                    continue
                if k < len(nums)-1 and nums[k] == nums[k+1]:
                    k-=1
                    continue
                if nums[j] + nums[k] == target:
                    triplets.append([nums[i],nums[j],nums[k]])
                    j = j + 1
                elif nums[j] + nums[k] > target:
                    k = k - 1
                else:
                    j = j + 1
        return triplets