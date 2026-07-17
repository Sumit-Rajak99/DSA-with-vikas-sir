class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s1 = []
        s2 = []
        for i in list(s):
            if i!= '#':
                s1.append(i)
            elif len(s1)>0:
                s1.pop()
        for j in list(t):
            if j != '#':
                s2.append(j) 
            elif len (s2)>0:
                s2.pop()
        return s1 == s2                    
        