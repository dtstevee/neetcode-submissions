class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_s = {}
        hash_t = {}
        
        for i in s:
            hash_s[i] = hash_s[i] + 1 if i in hash_s else 1
        
        for j in t:
            hash_t[j] = hash_t[j] + 1 if j in hash_t else 1
        
        return hash_s == hash_t
