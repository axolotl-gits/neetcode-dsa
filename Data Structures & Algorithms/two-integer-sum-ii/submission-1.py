class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # if (numbers[0] + numbers[-1]) < target:
        #     return []
        # else:
        l_ind, r_ind = 0, len(numbers) - 1;
        target_flag = False
        while not target_flag:
            if (numbers[l_ind] + numbers[r_ind]) == target:
                target_flag = True
                break;
            elif (numbers[l_ind] + numbers[r_ind]) < target:
                l_ind+=1
            elif (numbers[l_ind] + numbers[r_ind]) > target:
                r_ind-=1

        return [l_ind+1, r_ind+1]
