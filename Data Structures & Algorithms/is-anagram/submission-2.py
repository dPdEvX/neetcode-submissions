class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        sh={}
        th={}

        for i in range(0,len(s)):
            sh[s[i]]= sh.get(s[i],0)+1
            th[t[i]]=th.get(t[i],0)+1
        
        # for i in s:
        #     if sh.get(i)!=th.get(i):
        #         return False
        # return True
        return sh==th


        