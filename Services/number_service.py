class NumberService:

    @staticmethod
    def check_even_odd(num: int) -> str:
        if num % 2 == 0:
            return "Even"
        return "Odd"

    @staticmethod
    def check_prime(num: int) -> str:
        if num <= 1:
            return "Not Prime"

        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return "Not Prime"

        return "Prime"
