class Solution:
    def shift(self,c,x):
        return chr(ord(c)+x)
    def replaceDigits(self, s: str) -> str:
        chars=list(s)
        for i in range(1,len(chars),2):
            chars[i]=self.shift(chars[i-1],int(chars[i]))
        return ''.join(chars)
        