class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = dict()
        for i, a_str in enumerate(strs):
            sorted_str = "".join(sorted(a_str))
            if sorted_str in hash_map.keys():
                hash_map[sorted_str].append(i)
            else:
                hash_map[sorted_str] = [i]
        post_list = list()
        for k, v in hash_map.items():
            post_list.append([strs[index] for index in hash_map[k]])

        return post_list