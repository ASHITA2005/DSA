class Solution:
    def longestStrChain(self, words: list[str]) -> int:
        words_sorted = sorted(words, key = lambda x : len(x))
        print(words_sorted)
        dp = {}
        res = 1
        for word in words_sorted:
            dp[word] = 1
            for i in range(len(word)):
                prev = word[:i] + word[i+1:]
                if prev in dp:
                    dp[word] = max(dp[word], dp[prev]+1)
                    res = max(res, dp[word])
        return res

