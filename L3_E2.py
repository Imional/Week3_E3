class A:
    def hello(self):
        print("Hello from A")

class B(A):
    def hello(self):
        print("Hello from B")
        super().hello()

class C(A):
    def hello(self):
        print("Hello from C")
        super().hello()

class D(B, C):
    def hello(self):
        print("Hello from D")
        super().hello()

# Task 1: Create class E that inherits from C
class E(C):
    def hello(self):
        print("Hello from E")
        super().hello()

# Task 2: Create class F that inherits from B and E
class F(B, E):
    def hello(self):
        print("Hello from F")
        super().hello()

# Task 3: Create a class structure that causes MRO conflict
class X(A):
    pass

class Y(X):
    pass

class Z(X):
    pass

# This will raise an MRO conflict error
try:
    class W(Y, X, Z):
        pass
except TypeError as e:
    print(f"MRO Conflict Error: {e}")

# Print MRO for class F
print("MRO for class F:", F.mro())

# Demonstrate the inheritance
if __name__ == "__main__":
    f = F()
    print("\nCalling F.hello():")
    f.hello()