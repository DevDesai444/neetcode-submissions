class Solution:
    def encode(self, strs: List[str]) -> str:
        encode = ""
        for s in strs:
            encode += str(len(s)) + "#" + s
        return encode

    def decode(self, s: str) -> List[str]:
        decode = []
        i=0
        digit = {'0','1','2','3','4','5','6','7','8','9'}
        while i<len(s):
            if s[i] in digit:
                nc = ""
                while s[i] in digit:
                    nc+=s[i]
                    i+=1
                if s[i]=="#":
                    i+=1
                    decode.append(s[i:i+int(nc)])
                    i += int(nc)-1
            i+=1
        return decode