class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
         #Creation of the number_set
        num_1 = 0
        num_2 = len(numbers) - 1
        tmp = numbers[num_1] + numbers[num_2]
        output = [0,0]
        number_test = 0
        while (tmp != target and number_test <= len(numbers)):
            if(tmp > target):
                num_2 -= 1
            else:
                num_1 += 1
            tmp = numbers[num_1] + numbers[num_2]
            number_test += 1
        if(num_1 == num_2):
            print("Not found")
            return []
        output[0] = num_1 + 1
        output[1] = num_2 + 1
        return output