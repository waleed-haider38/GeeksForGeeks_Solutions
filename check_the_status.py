class Solution:
    def checkStatus(self, a, b, flag):
        # Case 1: flag False and exactly one of a or b non-negative
        if flag == False and ((a >= 0 and b < 0) or (a < 0 and b >= 0)):
            return True
        
        # Case 2: flag True and both a and b negative
        elif flag == True and a < 0 and b < 0:
            return True
        
        else:
            return False