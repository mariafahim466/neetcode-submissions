class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # my_dict = {} 

        # for num in nums: 
        #     if num in my_dict: 
        #         return True 
        #         my_dict[num] += 1 
        #     else: 
        #         my_dict[num] = 1
        
        # return False

        numset = set(nums)
        if len(nums) != len(numset): 
            return True 
        else: 
            return False