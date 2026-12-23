# A @staticmethod uses neither self nor cls; it just lives on the class
class MathHelp:
    @staticmethod
    def add(a, b):
        return a + b


print(MathHelp.add(3, 4))   # 7
