class Solution:
    # for encoding strategy using length-prefixing by prepending each string with its character length followed by a single delimiter character
    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(f"{len(s)}#{s}")
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0 
        while i < len(s):
            j = i 
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            start = j + 1
            end = start + length 
        
            res.append(s[start:end])
            i = end 
        
        return res 
