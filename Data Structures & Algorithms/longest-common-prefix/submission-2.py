class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        # result for common prefix
        res = ""

        # iterate throug all characters in the first string
        for i in range(len(strs[0])):
            # iterate through every single string
            for s in strs:
                # Out of bounds checker or the current character is not equal to first word character at index i will return current inputted result
                if i == len(s) or s[i] != strs[0][i]:
                    # return current result
                    return res
            # if we go through character that is in bounds and equivalent to third words charac ter at index i we will add to result
            res += strs[0][i]
        
        # once we have broken out of loop return result
        return res