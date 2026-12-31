class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        operators = {"+", "*", "-", "/"}
        stack = []
        def calc_res (p1, p2, t):
            if t == "*":
                return p1*p2
            if t == "+":
                return p1+p2
            if t == "-":
                return p2-p1
            if t == "/":
                if (p1<0 and p2<0) or (p1>0 and p2>0):
                    return abs(p2)//abs(p1)
                else:
                    return -1 * (abs(p2)//abs(p1))

        for t in tokens:
            if t in operators:
                p1 = stack.pop()
                p2 = stack.pop()
                r = str(calc_res(int(p1), int(p2), t))
                print(p2, t, p1, "=", r)
                stack.append(r)
            else:
                stack.append(t)
        
        return int(stack[-1])
                
            


        