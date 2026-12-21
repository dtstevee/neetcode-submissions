class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        hash_map = {}

        for item in strs:
            temp_hash = {}
            for j in item:
                temp_hash[j] = temp_hash[j] + 1 if j in temp_hash else 1

            freeze_hash = tuple(sorted(temp_hash.items()))
            
            if freeze_hash in hash_map:
                hash_map[freeze_hash].append(item)
            else:
                hash_map[freeze_hash] = [item]
        
        return list(hash_map.values())
                