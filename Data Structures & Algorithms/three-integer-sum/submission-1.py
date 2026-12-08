class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        length = len(nums)
        arrays = set()
        
        for a in range(length - 2):
            b = a + 1
            c = length - 1
            
            while b < c:
                twoSum = nums[b] + nums[c]
                
                if twoSum == -nums[a]:
                    threeNum = [nums[a], nums[b], nums[c]]
                    arrays.add(tuple(threeNum))
                    #Aquí yo sabia que esto iba a causar un loop infinito pero no sé que hacer para detenerlo, por ejemplo voy a aumentar la b, solo porque si, pero ocupo saber que hacer lo mas optimo
                    b += 1
                elif twoSum < -nums[a]:
                    b += 1
                else:
                    c -= 1
                        
                
        return [list(arr) for arr in arrays]