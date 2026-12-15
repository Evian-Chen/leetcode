class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxLen = 0
        freq = [0] * 26
        left, right = 0, 0

        while right != len(s):
            index = ord(s[right]) - 65
            freq[index] += 1

            cur_len = right-left+1
            if cur_len - max(freq) > k:
                l_index = ord(s[left]) - 65
                freq[l_index] -= 1
                left += 1
                cur_len -= 1
            right += 1
            maxLen = max(maxLen, cur_len)
        return maxLen
