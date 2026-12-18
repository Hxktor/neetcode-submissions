class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n 
        prefix = [1] * n
        postfix = [1] * n 
        # product of the ith element to the left not inclduing the ith element 
        for i in range(1,n):
            prefix[i] = prefix[i -1] * nums[i-1]
        # product of the ith element to the right except self 
        for i in range(n-2 , -1 , -1):
            postfix[i] = postfix[i + 1] * nums[i + 1]
        for i in range(n):
            output[i] = prefix[i] * postfix[i]
        return output        