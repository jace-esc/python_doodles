import re


class Solution:
    def romanToInt(self, s: str) -> int:
        index = 0
        # I before any symbol but I itselt means -1 that
        if s == "I":
            final = 1
        elif s == "V":
            final = 5
        elif s == "X":
            final = 10
        elif s == "L":
            final = 50
        else:
            final = -1

        re.findall("I", s)

        return final


def main():
    example = "I"
    solver = Solution()
    print(solver.romanToInt(example))


if __name__ == "__main__":
    main()
