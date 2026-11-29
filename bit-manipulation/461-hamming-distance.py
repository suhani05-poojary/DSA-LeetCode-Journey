class Solution(object):
    def hammingDistance(self,x,y):
        num=x^y
        count=0
        while num>0:
            count+=num&1
            num=num>>1
        return count
