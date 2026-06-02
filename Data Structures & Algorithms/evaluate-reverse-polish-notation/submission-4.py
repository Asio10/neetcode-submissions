class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        sol=0
        for i in tokens:
            if i=="+":
                op1=stack.pop()
                op2=stack.pop()
                sol=op1+op2
                stack.append(sol)
            elif i=="-":
                op1=stack.pop()
                op2=stack.pop()
                sol=op2-op1
                stack.append(sol)
            elif i=="*":
                op1=stack.pop()
                op2=stack.pop()
                sol=op1*op2
                stack.append(sol)
            elif i=="/":
                op1=stack.pop()
                op2=stack.pop()
                sol=int(op2/op1)
                stack.append(sol)
            else:
                stack.append(int(i))
        return stack[0]