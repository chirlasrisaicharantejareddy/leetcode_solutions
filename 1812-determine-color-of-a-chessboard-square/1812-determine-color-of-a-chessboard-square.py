class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        d={'a':1,'b':2,'c':3,'d':4,'e':5,'f':6,'g':7,'h':8}
        value1=coordinates[0]
        value2=coordinates[1]
        final=d[value1]+int(value2)
        if final%2!=0:
            return True
        else:
            return False

        