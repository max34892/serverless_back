class ArrayService:

    @staticmethod
    def find_largest(arr: list) -> int:
        largest = arr[0]

        for num in arr:
            if num > largest:
                largest = num

        return largest
