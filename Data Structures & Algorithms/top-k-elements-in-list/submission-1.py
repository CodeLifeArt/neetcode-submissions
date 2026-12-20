class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        prev_map=defaultdict(int)
        result=[]
        for i in nums:
            prev_map[i]+=1
        result=sorted(prev_map,key=prev_map.get,reverse=True)

        return result[:k]