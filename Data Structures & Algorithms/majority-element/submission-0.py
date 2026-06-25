class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count={}
        for i in nums:
            count[i]=count.get(i,0)+1
        max_ele=0
        max_count=0
        for key,value in count.items():
            if value>max_count:
                max_count=value
                max_ele=key
        return max_ele
        