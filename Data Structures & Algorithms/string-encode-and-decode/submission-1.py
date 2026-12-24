class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_parts = []
        for string in strs:
            encoded_parts.append(f"{len(string)}#{string}")
        return "".join(encoded_parts)

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1

            word_len = int(s[i:j])
            begging_of_slice = j + 1
            end_of_slice = begging_of_slice + word_len
            decoded_strs.append(s[begging_of_slice:end_of_slice])
            i = end_of_slice
        return decoded_strs
        
