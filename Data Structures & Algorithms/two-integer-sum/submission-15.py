class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indicies = {}
        # iterate thrugh nums but want to keep track of item and index
        for i ,n in enumerate(nums):
            '''
            target = 7 
            3,4,5,6
            n = 3
            diff = 7-3 = 4
            indiies = {3:0,}
            n = 4 diff target - n 7 -4 = 3
            3 is in idncies true 
            return[indicies[diff],i]
            indicies[3] 
            i = 1 
            
            '''
            diff = target - n 
            if diff in indicies:
                return[indicies[diff] , i]
            indicies[n] = i
        return []
            
        

      
         
