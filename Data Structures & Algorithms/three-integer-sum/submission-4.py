class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        length = len(nums)
        triplets = set()
        
        for a in range(length - 2):
            b = a + 1
            c = length - 1
            
            while b < c:
                pair_sum = nums[b] + nums[c]
                if pair_sum == -nums[a]:
                    triplets.add((nums[a], nums[b], nums[c]))
                    b += 1
                elif pair_sum < -nums[a]:
                    b += 1
                else:
                    c -= 1
                        
                
        return [list(triplet) for triplet in triplets]