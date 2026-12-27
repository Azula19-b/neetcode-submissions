class Solution:

    def encode(self, strs):
        return "".join(str(len(w)) + "#" + w for w in strs)

    def decode(self, s):
        result = []
        i = 0

        while i < len(s):
            j = s.find("#", i)
            length = int(s[i:j])
            i = j + 1

            result.append(s[i:i + length])
            i += length

        return result