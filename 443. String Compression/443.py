class Solution:
    def compress(self, chars: list[str]) -> int:
        cur_index = 0
        next_index = 0
        count = 0
        sub_s = ""

        while next_index != len(chars)-1:
            if chars[cur_index] == chars[next_index]:
                count += 1
            else:
                sub_s += chars[cur_index]
                cur_index = next_index
                if count != 1:
                    sub_s += str(count)
                count = 1
            next_index += 1

        # b, c, 1
        sub_s += chars[cur_index]
        if chars[cur_index] == chars[next_index]:
            count += 1
            if count != 1:
                sub_s += str(count)
        else: 
            if count != 1:
                sub_s += str(count)
            sub_s += chars[next_index]


        chars.clear()
        for c in sub_s:
            chars.append(c)
        return len(chars)
        
