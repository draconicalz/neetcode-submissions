class Solution:
    def minimumPushes(self, word: str) -> int:
        occurences = defaultdict(int)
        for c in word:
            occurences[c] += 1

        occurencesList = []
        for c, value in occurences.items():
            occurencesList.append(value)
        occurencesList.sort(reverse = True)
        
        k = 8
        cur = 1
        res = 0
        for num in occurencesList:
            if k == 0: 
                k = 8
                cur += 1
            k -= 1
            res += (cur * num)
        return res




