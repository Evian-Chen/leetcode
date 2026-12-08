class Solution:
    def parseBoolExpr(self, expression: str) -> bool:
        stack = []
        for e in expression:
            if e not in (",", "(", ")"):
                stack.append(e)
                print(stack)

            if e == ")":
                vals, operand = self.get_vals(stack)
                print(vals, operand)
                res = ""
                if operand == "&":
                    res = self.parse_and(vals)
                elif operand == "|":
                    res = self.parse_or(vals)
                elif operand == "!":
                    res = self.parse_not(vals)
                ind = len(vals) + 1
                for i in range(len(vals) + 1):
                    stack.pop()
                stack.append(res)

        return False if stack[0] == "f" else True


    def parse_and(self, vals):
        if "f" in vals:
            return "f"
        return "t"

    def parse_or(self, vals):
        if "t" in vals:
            return "t"
        return "f"

    def parse_not(self, vals):
        if vals == "t":
            return "f"
        return "t"

    def get_vals(self, stack):
        ans = ""
        operand = ""
        for i in range(len(stack)-1, -1, -1):
            if stack[i] in ("t", "f"):
                ans += stack[i]
                operand = stack[i-1]
            else:
                break
        return ans, operand
