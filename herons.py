#Triangle based for Herons Formula
a=float(input("Enter the value of a:"))
b=float(input("Enter the value of b:"))
c=float(input("Enter the value of c:"))
print(a,b,c)
s=(a+b+c)/2
area = (s*(s-a)*(s-b)*(s-c))**0.5
print("Area of the triangle:",area)
