class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        if len(s) < k: return False

        counts = defaultdict(int)
        for c in s:
            counts[c] += 1
        
        odds = 0
        for count in counts.values():
            if count % 2: odds += 1
            if odds > k: return False
        return True
