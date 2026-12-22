class Solution:
    def partition(self, s: str) -> list[list[str]]:
        n = len(s); n1 = n + 1  # enumerate valid prefixes (palindromes) and start of their remainder in s 
        
        pal = [[False] * n for _ in range(n)]          # pal[i][j] = s[i..j] inclusive is a palindrome
        for c in range(n):
            for l, r in ((c, c), (c, c + 1)):          # odd center, then even center
                while l >= 0 and r < n and s[l] == s[r]:
                    pal[l][r] = True
                    l -= 1; r += 1
        prefixes = []
        push = prefixes.append
        for i in range(n):
            pi = pal[i]
            push([
                # (s[i:e + 1], e + 1) for e in range(i, n) if pi[e]
                (s[i:e + 1], e + 1) for e,v in enumerate(pi) if v
            ])
        # prefixes = [
        #     [(s[i:e + 1], e + 1) for e in range(i, n) if pal[i][e]] 
        #     for i in range(n)
        # ]
        # prefixes = [
        #     [(p, j) for j in range(i + 1, n1) if (p := s[i:j]) == p[::-1]] 
        #     for i in range(n)
        # ]
        
        o, b = [], []
        def f(i, _pre=prefixes, _b=b, _push=b.append, _pop=b.pop, _out=o.append, _n=n):
            for p, j in _pre[i]:
                if j != n:
                    _push(p)
                    f(j)
                    _pop()
                else:
                    _out(_b + [p]); return
        f(0)
        return o