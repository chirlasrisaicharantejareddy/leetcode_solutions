class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        L = []
        alice = 0
        bob = 0
        for i in range(len(rain) - 1):
            if rain[i] == 1 and rain[i + 1] == 1:
                if alice <= bob:
                    L.append("Alice")
                    alice += 1
                else:
                    L.append("Bob")
                    bob += 1
            elif rain[i] == 1:
                L.append("Bob")
                bob += 1
            else:
                L.append("None")
        if rain[-1] == 1:
            L.append("Bob")
            bob += 1
        else:
            L.append("None")
        return L