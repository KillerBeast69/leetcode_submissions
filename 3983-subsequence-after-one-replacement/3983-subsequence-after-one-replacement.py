class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        a, b = 0, 0

        if n > m:
            return False

        for c in t:
            if s[b] == c and b < n:
                b += 1

            b = max(b, a + 1)

            if s[a] == c and a < n:
                a += 1
            
            if b == n:
                return True

        return False