class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        length = len(sorted_nums)
        arrays = set()
        
        for a in range(length - 2):
            b = a + 1
            c = length - 1
            
            while b < c:
                twoSum = sorted_nums[b] + sorted_nums[c]
                
                if twoSum == -sorted_nums[a]:
                    threeNum = [sorted_nums[a], sorted_nums[b], sorted_nums[c]]
                    arrays.add(tuple(threeNum))
                    #Aquí yo sabia que esto iba a causar un loop infinito pero no sé que hacer para detenerlo, por ejemplo voy a aumentar la b, solo porque si, pero ocupo saber que hacer lo mas optimo
                    b += 1
                elif twoSum < -sorted_nums[a]:
                    b += 1
                else:
                    c -= 1
                        
                
        return [list(arr) for arr in arrays]