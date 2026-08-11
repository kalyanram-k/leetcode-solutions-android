class Solution(object):
    def maximumWealth(self, accounts):
      kalyan=[]
      for i in range(len(accounts)):
        kalyan.append(sum(accounts[i]))
      return max(kalyan)
