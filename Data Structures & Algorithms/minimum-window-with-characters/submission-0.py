class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if s == "":
            return ""
        window , required = {} , {}
        for c in  t:
            window[c] = window.get(c,0)+1
        l = 0
        r = 0
        have , need = 0 , len(window)
        res , relen = [-1,-1] , float("infinity")

        for r in range (len(s)):
            c = s[r]
            required[c] = required.get(c,0)+1
            if c in window:
                if window[c] == required[c]:
                    have += 1
                while have == need:
                    if (r-l+1)< relen:
                        res = [l,r]
                        relen = r-l+1
                    required[s[l]] -= 1
                    if s[l] in window and required[s[l]] < window[s[l]]:
                        have -= 1
                    l+= 1

        l,r = res
        return s[l:r+1] if relen != float("infinity") else ""

