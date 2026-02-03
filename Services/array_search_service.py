class array_search_service:

    @staticmethod
    def betichod(arr : list, target : int):
        result = 0
        for ind, value in enumerate(arr):
            if value == target:
                return ind
        return -1

