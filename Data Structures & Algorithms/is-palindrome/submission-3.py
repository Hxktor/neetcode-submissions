class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''
        approach: check if string is palindrome 
        return true if it is and false otherwise
        ingore all no alpha numeric chars 
        left and right ptr to compare vlaues 
        for the current char lets set it to lowercase for case sensitive 
        and for non alpha numeric like a space we can skip
        '''
        left , right = 0 ,  len(s) - 1
        while left < right:
            while left < right and  not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -=1 
            if s[left].lower() != s[right].lower():
                return False 
            left += 1
            right -= 1 
        return True 

    
        