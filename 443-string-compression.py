"""
443. String Compression - Medium
https://leetcode.com/problems/string-compression/
Pattern: Two Pointers (read / write)
Time: O(n)   Space: O(1)
"""


class Solution:
    def compress(self, chars: list[str]) -> int:
        write = 0
        count = 1

        for read in range(1, len(chars)):
            if chars[read] == chars[read-1]:
                count += 1
            elif count == 1:
                chars[write] = chars[read-1]
                write += 1
            else:
                chars[write] = chars[read-1]
                write += 1
                for d in str(count):
                    chars[write] = d
                    write += 1
                count = 1

        if count != 1:
            chars[write] = chars[len(chars)-1]
            write += 1
            for d in str(count):
                chars[write] = d
                write += 1
        else:
            chars[write] = chars[len(chars)-1]
            write += 1

        return write


if __name__ == "__main__":
    sol = Solution()

    def check(chars, expected):
        n = sol.compress(chars)
        assert n == len(expected) and chars[:n] == expected, (chars[:n], expected)

    check(["a","a","b","b","c","c","c"], ["a","2","b","2","c","3"])
    check(["a"], ["a"])
    check(["a","b","b","b","b","b","b","b","b","b","b","b","b"], ["a","b","1","2"])
    check(["a","b","c"], ["a","b","c"])
    check(["a","a","a","b"], ["a","3","b"])
    print("all tests passed")