class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        match=strs[0]
        for i in range(1,len(strs)):
            j=0
            localMatch=""
            for  j in range(min(len(match),len(strs[i]))):

                if strs[i][j] ==match[j]:
                    localMatch+=strs[i][j]
                else:
                    break
            if len(localMatch)<len(match):
                    match=localMatch

        return match 
                



            



        