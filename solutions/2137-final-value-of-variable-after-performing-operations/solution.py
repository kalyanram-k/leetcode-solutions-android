class Solution(object):
    def finalValueAfterOperations(self, operations):
        x=0
        for i in range(len(operations)):
            if "--X" == operations[i] or "X--"== operations[i]:
                x-=1
            else :
                x+=1
        return x
