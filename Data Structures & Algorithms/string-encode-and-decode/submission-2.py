class Solution:

    def encode(self, strs: List[str]) -> str:
        res_str = ""
        for s in strs:
            res_str += str(len(s)) + "#" + s
        return res_str

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i<len(s):
            j = i
            while s[j] != "#":
                j += 1
            word_len = int(s[i:j])
            i = j+1
            res.append(s[i : i+word_len])
            i += word_len
        return res