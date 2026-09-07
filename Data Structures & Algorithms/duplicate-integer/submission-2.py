# class Solution:
#     def hasDuplicate(self, nums: List[int]) -> bool:
#         count = 0
#         for i in range(0,len(nums)):
#             for j in range(i+1,len(nums)):
#                 if nums[i] == nums[j]:
#                     count += 1
#         if count > 0:
#             return True
#         else:
#             return False


class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freq_table = {}

        for i in nums:
            if i in freq_table:
                freq_table[i] += 1
            else:
                freq_table[i] = 1
        dect_val = freq_table.values()

        for j in dect_val:
            if j > 1:
                return True
        return False