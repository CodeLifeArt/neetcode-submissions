class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        prev_maps=defaultdict(list)
        groups=[]
        for word in strs:
            characters=[0]*26
            for i in word:
                characters[ord(i)-ord('a')]+=1
            character_key=str(characters)
            prev_maps[character_key].append(word)

        return list(prev_maps.values())

        