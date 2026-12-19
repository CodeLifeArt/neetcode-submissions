class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        character_set=[0]*26

        for i in s:
            character_set[ord(i)-ord('a')]+=1
        
        for i in t:
            character_set[ord(i)-ord('a')]-=1
        
        return all([i==0 for i in character_set])