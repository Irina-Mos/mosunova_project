class FourNumbers:

    @staticmethod
    def max_number(num_1: float, num_2: float, num_3: float, num_4: float):
        num_list = [num_1, num_2, num_3, num_4]
        max_num = max(num_list)
        return max_num

    @staticmethod
    def min_number(num_1: float, num_2: float, num_3: float, num_4: float):
        num_list = [num_1, num_2, num_3, num_4]
        min_num = min(num_list)
        return min_num

    @staticmethod
    def arithmetic_mean(num_1: float, num_2: float, num_3: float, num_4: float):
        num_list = [num_1, num_2, num_3, num_4]
        avg = (sum(num_list) / len(num_list))
        return avg

    @staticmethod
    def factorial(num: int):
        total = 1
        for i in range(1, num + 1):
            total *= i
        return total


print(FourNumbers.arithmetic_mean(2, 3, 8, 5))
print(FourNumbers.factorial(5))
print(FourNumbers.min_number(3.1, 3.11,15, 3.15))