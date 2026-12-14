class Recursion:

    # store lists as class variables
    numbers = [ 9, 4, 8, 10, 2, 4, 8, 3, 14, 4, 8]

    numb_2 = [  8, 10, 2, 14, 4]

    numb_3 = [  260, 720, 225, 179, 101, 767, 167, 200, 157, 289,
                318, 303, 153, 290, 201, 594, 457, 607, 592, 246
    ]
    numb_4 = [  260, 720, 225, 179, 101, 767, 167, 200, 157, 289,
                318, 303, 153, 290, 201, 594, 457, 607, 592, 246,
                132, 135, 584, 432, 591, 204, 417, 405, 362, 658,
                136, 751, 583, 536, 293, 493, 431, 780, 563, 703,
                400, 618, 397, 320, 513, 708, 319, 317, 685, 347,
                758, 439, 145, 378, 158, 384, 551, 110, 408, 648,
                847, 498,  50,  19,     # 64 numbers
    ]


    def __init__(self):
        """
        Constructor.
        """

    def sum(self, _numbers) -> int:
        """
        Return sum of numbers using recursion.
        Follow steps:
        1. Return 0 for an empty list of numbers.
        2. Split the problem by removing the first number `n1` from the list leaving `r` as remaining list (sub-problem).
        3. Invoke `sum(r)` recursively on the remaining list.
        4. Combine the result for the sub-problem with the first number `n1`: `return n1 + sum(r)`.
        """
        # your code
        if len(_numbers) == 0:
            return 0
        return _numbers[0] + self.sum(_numbers[1:])


    def fib(self, _n) -> int:
        """
        Return value of n-th Fibonacci number.
        - input: n=8
        - output: 21
        """
        # your code
        if _n <= 1:
            return _n
        return self.fib(_n - 1) + self.fib(_n - 2)



    def fib_memo(self, _n, memo=None) -> int:
        """
        Return value of n-th Fibonacci number using memoization.
        - input: n=8
        - output: 21
        """
        # your code
        if memo is None:
            memo = {0: 0, 1: 1}
        if _n not in memo:
            memo[_n] = self.fib_memo(_n - 1, memo) + self.fib_memo(_n - 2, memo)
        return memo[_n]


    def fib_gen(self, _n):
        """
        Return a generator object that yields two lists, one with n and the
        other with corresponding fib(n).
        input: n=16
        output: generator object that produces:
        .. code-block:: ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16],
        .. code-block::  [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987])
        """
        # your code
        indices = list(range(_n + 1))
        values = [self.fib(i) for i in indices]
        yield (indices, values)


    def perm(self, _numbers) -> list:
        """
        Return permutation (all possible arrangements) for a given input list.
        - input: [1, 2, 3]
        - output: [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
        """
        # your code
        if len(_numbers) == 0:
            return [[]]
        result = []
        for i in range(len(_numbers)):
            current = _numbers[i]
            remaining = _numbers[:i] + _numbers[i+1:]
            for p in self.perm(remaining):
                result.append([current] + p)
        return result


    def pset(self, _numbers) -> list:
        """
        Return powerset (set of all subsets) for a given input list.
        - input: [1, 2, 3]
        - output: powerset, [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
        """
        # your code
        if len(_numbers) == 0:
            return [[]]
        rest_pset = self.pset(_numbers[1:])
        with_first = [[_numbers[0]] + subset for subset in rest_pset]
        return rest_pset + with_first


    def find(self, _numbers, match_func) -> list:
        """
        Return list of elements n for which match_func(n) evaluates True.
        """
        # your code
        if not _numbers:
            return []
        head = [_numbers[0]] if match_func(_numbers[0]) else []
        return head + self.find(_numbers[1:], match_func)

    def find_adjacent(self, pair, _numbers, _i=0) -> list:
        """
        Return list of indexes of adjacent numbers in _numbers.
        """
        # your code
        def helper(idx):
            if idx + 1 >= len(_numbers):
                return []
            match = [idx] if _numbers[idx] == pair[0] and _numbers[idx + 1] == pair[1] else []
            return match + helper(idx + 1)

        return helper(0)


    def find_pairs(self, n, _numbers) -> list:
        """
        Return list of pairs from _numbers that add to n,
        any pair, any order, no duplicates.
        """
        # your code
        def helper(nums, seen, found):
            if not nums:
                return found
            curr = nums[0]
            target = n - curr
            if target in seen:
                p = sorted([target, curr])
                if p not in found:
                    found.append(p)
            seen.add(curr)
            return helper(nums[1:], seen, found)

        res = helper(_numbers, set(), [])
        return sorted(res, key=lambda p: (p[0], p[1]))


    def find_all_sums(self, n, _numbers) -> list:
        """
        Return all combinations of numbers in _numbers that add to n,
        (any pair, any order, no duplicates).
        """
        # your code
        if n <= 0 or not _numbers:
            return []

        nums = sorted(_numbers, reverse=True)
        suffix_sums = [0] * (len(nums) + 1)
        for i in range(len(nums) - 1, -1, -1):
            suffix_sums[i] = suffix_sums[i + 1] + nums[i]

        results = []
        seen = set()

        def backtrack(index, target, path):
            if target == 0:
                sol = sorted(path)
                key = tuple(sol)
                if key not in seen:
                    seen.add(key)
                    results.append(sol)
                return
            if index >= len(nums) or target < 0 or suffix_sums[index] < target:
                return  # stop further exploring the search-tree

            # include current number
            if nums[index] <= target:
                path.append(nums[index])
                backtrack(index + 1, target - nums[index], path)
                path.pop()

            # skip current number
            backtrack(index + 1, target, path)

        backtrack(0, n, [])
        return sorted(results, key=lambda s: (len(s), s[0]))