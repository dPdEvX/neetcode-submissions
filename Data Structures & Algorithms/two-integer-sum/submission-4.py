class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        inc={}
        for i,n in enumerate(nums):
            inc[n]=i
        for i,n in enumerate(nums):
            diff=target-n
            if diff in inc and inc[diff] !=i:
                return [i,inc[diff]]