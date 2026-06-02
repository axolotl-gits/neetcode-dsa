class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = list()
        nums = sorted(nums)
        len_nums = len(nums)
        for i, target in enumerate(nums):
            target = -target;
            j, k = i+1, len_nums-1;
            while j<k:
                if nums[j]+nums[k] == target:
                    if [-target, nums[j], nums[k]] not in triplets:
                        triplets.append([-target, nums[j], nums[k]])
                    j+=1;k-=1
                elif nums[j] + nums[k] > target:
                    k-=1
                elif nums[j] + nums[k] < target:
                    j+=1

        return triplets
        