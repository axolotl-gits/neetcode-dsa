class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = dict()
        freq_arr = [[] for i in range(len(nums)+1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for n, c in count.items():
            freq_arr[c].append(n)
        
        res=list()

        for i in range(len(freq_arr) - 1, 0, -1):
            for n in freq_arr[i]:
                res.append(n)
                if len(res) == k:
                    return res