class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        d={}
        max_ele=0
        max_count=0
        for i in nums:
            count=d.get(i,0)+1
            d[i]=count
            if count>max_count:
                max_count=count
                max_ele=i
        return max_ele
        