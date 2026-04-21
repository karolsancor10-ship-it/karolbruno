import math

class PSP2:
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.n = len(x)

    def promedio(self, lista):
        return sum(lista) / len(lista)

    def calcular_b1(self):
        num = sum([(self.x[i] - self.promedio(self.x)) * (self.y[i] - self.promedio(self.y)) for i in range(self.n)])
        den = sum([(self.x[i] - self.promedio(self.x)) ** 2 for i in range(self.n)])
        return num / den

    def calcular_b0(self):
        return self.promedio(self.y) - self.calcular_b1() * self.promedio(self.x)

    def calcular_r(self):
        num = sum([(self.x[i] - self.promedio(self.x)) * (self.y[i] - self.promedio(self.y)) for i in range(self.n)])
        den = (sum([(self.x[i] - self.promedio(self.x)) ** 2 for i in range(self.n)]) *
               sum([(self.y[i] - self.promedio(self.y)) ** 2 for i in range(self.n)])) ** 0.5
        return num / den

    def calcular_r2(self):
        return self.calcular_r() ** 2

    def predecir(self, xk):
        return self.calcular_b0() + self.calcular_b1() * xk
