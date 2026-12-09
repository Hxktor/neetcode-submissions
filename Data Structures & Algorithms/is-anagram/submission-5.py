class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        create two sets , for each character keep track of 
        the char ->   times it been seen 

        '''
        if len(s) != len(t):
            return False
        countS, countT = {} , {} # char -> times its been seen

        for c in s:
            countS[c] = countS.get(c,0) + 1
        for c in t:
            countT[c] = countT.get(c,0) + 1
        return countS == countT
        
