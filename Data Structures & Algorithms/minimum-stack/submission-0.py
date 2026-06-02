class MinStack:

    def __init__(self):
        self.pila=[]
        self.minimo=[]
    def push(self, val: int) -> None:
        self.pila.append(val)
        val=min(val,self.minimo[-1] if self.minimo else val)
        self.minimo.append(val)
    def pop(self) -> None:
        self.pila.pop()
        self.minimo.pop()
    def top(self) -> int:
        return self.pila[-1]

    def getMin(self) -> int:
        return self.minimo[-1]
