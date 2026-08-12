class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        out =[]
        for i in range(len(candies)):
            sum = candies[i] + extraCandies 
            if sum>=max(candies):
               out.append(True)
            else :
               out.append(False)
        return out
