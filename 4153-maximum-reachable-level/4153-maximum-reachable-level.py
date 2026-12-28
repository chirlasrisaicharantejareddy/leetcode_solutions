class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while True:
            if x<70:
                if t>=fastRate:
                    x+=1
                    t-=fastRate
                else:
                    break
            else:
                if t>=slowRate:
                    x+=1
                    t-=slowRate
                else:
                    break
        if x>100:
            return 100
        else:
            return x






        