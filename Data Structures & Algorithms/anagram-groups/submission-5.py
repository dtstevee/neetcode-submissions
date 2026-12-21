class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        from collections import defaultdict, Counter
        
        hash_map = defaultdict(list)

        for item in strs:
            temp_hash = tuple(sorted(Counter(item).items()))
            hash_map[temp_hash].append(item)
        
        return list(hash_map.values())
                