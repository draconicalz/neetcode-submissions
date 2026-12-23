class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[len(s)] = True
         
        for i in range(len(s) - 1, -1, -1): #reverse iteration from end of word
            for w in wordDict: # go through each word in our dict
                if (i + len(w)) <= len(s) and s[i : i + len(w)] == w: # if word fits in the space we have and the the word thats already in the space is the word we have
                    dp[i] = dp[i + len(w)] # True if we can get to the end of the word
                if dp[i]: break # skip if we get a valid solution to the subproblem
        return dp[0] # return if we can finish the subproblem from 0