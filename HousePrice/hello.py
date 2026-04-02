a = 10
print(a)

dict_a = {"A":2, "B": 7}
print (dict_a)

class Test:
    def __init__(self) -> None:
        pass

    def add_number(self, a, b):
        return a + b

print(Test.add_number(Test, 3, 4))
