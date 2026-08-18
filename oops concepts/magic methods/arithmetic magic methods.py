#
# class MyClass:
#     def __repr__(self):
#         return "Developer Object"
# obj=MyClass()
# print(obj)
# class Employee:
#     def __init__(self,name,employee_id,salary):
#         self.name=name
#         self.employee_id=employee_id
#         self.salary=salary
#     def __str__(self):
#         return f"{self.name} - Employee ID: {self.employee_id}"
#     def __repr__(self):
#         return f"Employee(name='{self.name}',employee_id={self.employee_id},salary={self.salary})"
# e1=Employee("Kalyani",101,30000)
# print(e1)
# print(repr(e1))
# # print(f"{e1}")
# class Product:
#     def __init__(self,name,price,quantity):
#         self.name=name
#         self.price=price
#         self.quantity=quantity
#     def __str__(self):
#         return f"{self.quantity} {self.name} cost is {self.price}"
#     def __repr__(self):
#         return f"Product(name='{self.name}',price={self.price},quantity={self.quantity})"
# p1=Product("pen",500,5)
# print(p1)
# print(repr(p1))
# print(f"{p1}")
# class Product:
#     def __init__(self,name,price):
#         self.name=name
#         self.price=price
#
#     def __str__(self):
#         return f"{self.name} costs {self.price}"
#
# p=Product("Laptop",80000)
#
# print(p)
# print(repr(p))
# #
# class Box:
#     def __init__(self,items):
#         self.items=items
#     def __sub__(self,other):
#         s3=self.items-other.items
#         return Box(s3)
#     def __str__(self):
#         return f"Box({self.items})"
# b1=Box(50)
# b2=Box(20)
# print(b1-b2)
# class Box:
#     def __init__(self,items):
#         self.items=items
#     def __add__(self,other):
#         b3=self.items+other.items
#         return Box(b3)
#     def __str__(self):
#         return f"Box({self.items})"
# b1=Box(90)
# b2=Box(10)
# print(b1+b2)
# class Box:
#     def __init__(self,items):
#         self.items=items
#     def __add__(self,other):
#         if isinstance(other,Box):
#             b3=self.items+other.items
#             return Box(b3)
#         return NotImplemented
#     def __str__(self):
#         return f"Total {self.items} Items"
# b1=Box(19)
# b2=Box(20)
# print(b1+b2)
# class Money:
#     def __init__(self,amount):
#         self.amount=amount
#     def __add__(self,other):
#         if isinstance(other,Money):
#             k=self.amount+other.amount
#             return Money(k)
#         return NotImplemented
#     def __sub__(self,other):
#         if isinstance(other,Money):
#             k=self.amount-other.amount
#             return Money(k)
#         return NotImplemented
#     def __mul__(self,other):
#         if isinstance(other, Money):
#             k = self.amount * other.amount
#             return Money(k)
#         return NotImplemented
#     def __truediv__(self,other):
#         if isinstance(other,Money):
#             k=self.amount/other.amount
#             return Money(k)
#         return NotImplemented
#     def __floordiv__(self,other):
#         if isinstance(other,Money):
#             k=self.amount//other.amount
#             return Money(k)
#         return NotImplemented
#     def __mod__(self,other):
#         if isinstance(other,Money):
#             k=self.amount%other.amount
#             return Money(k)
#         return NotImplemented
#     def __str__(self):
#         return f"Rs.{self.amount}"
# m1=Money(500)
# m2=Money(200)
# print(m1+m2)
# print(m1-m2)
# print(m1*m2)
# print(m1/m2)
# print(m1//m2)
# print(m1%m2)
# print(m1+"hello")
# class Product:
#     def __init__(self,name,price,qty):
#         self.name=name
#         self.price=price
#         self.qty=qty
#     def __str__(self):
#         return f"{self.name} - Rs.{self.price} - Quantity: {self.qty}"
#     def __repr__(self):
#         return self.name
#
# p1 = Product("Laptop", 80000, 2)
# p2 = Product("Mouse", 800, 5)
# p3 = Product("Keyboard", 1500, 3)
# l=[p1,p2,p3]
# print(l)
# # print(p1)
# class Product:
#     def __init__(self,name,price):
#         self.name=name
#         self.price=price
#     def __eq__(self,other):
#         if isinstance(other,Product):
#             return self.price==other.price
#         return NotImplemented
#     def __hash__(self):
#         return self.price
# p1=Product("Laptop",80000)
# p2=Product("Laptop",80000)
# p3=Product("Phone",20000)
# print(p1==p2)
# print(p1==p3)
# print(hash(p1)==hash(p2))
# products={p1,p2,p3}
# print(len(products))
# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def __eq__(self,other):
#         if isinstance(other,Student):
#             return self.marks==other.marks
#         return NotImplemented
#     def __hash__(self):
#         return self.marks
#     def __lt__(self,other):
#         if isinstance(other, Student):
#             return self.marks < other.marks
#         return NotImplemented
#     def __le__(self,other):
#         if isinstance(other,Student):
#             return self.marks<=other.marks
#         return NotImplemented
#     def __gt__(self,other):
#         if isinstance(other,Student):
#             return self.marks>other.marks
#         return NotImplemented
#     def __ge__(self,other):
#         if isinstance(other,Student):
#             return self.marks>=other.marks
#         return NotImplemented
#     def __repr__(self):
#         return f"{self.name}:{self.marks}"
# s1=Student("Kalyani",85)
# s2=Student("Meenakshi",75)
# s3=Student("Anu",85)
# print(s1==s2)
# print(s1==s3)
#
# print(s2<s1)
# print(s2<=s1)
#
# print(s1>s2)
# print(s1>=s2)
#
# print(hash(s1)==hash(s3))
# s=[s1,s2,s3]
# s.sort()
# print(s)
# print(hash(s1))
# print(hash(s3))
# class ShoppingCart:
#     def __init__(self,name):
#         self.name=name
#         self.items=[]
#     def add(self,item):
#         self.items.append(item)
#
#     def __len__(self):
#         return len(self.items)
#     def __contains__(self,item):
#         return item in self.items
#     def __str__(self):
#         return f"{self.name} {len(self.items)}"
#     def __repr__(self):
#         return f"{self.items}"
# s1=ShoppingCart("Electronics")
# s1.add("Laptop")
# s1.add("mouse")
# s1.add("keyboard")
# print(len(s1))
# print("mouse" in s1)
# print("tab" in s1)
# print(s1)
# print(repr(s1))
# class Countup:
#     def __init__(self,start,stop):
#         self.start=start
#         self.stop=stop
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.start>self.stop:
#             raise StopIteration
#         value=self.start
#         self.start+=1
#         return value
# c=Countup(1,5)
# for n in c:
#     print(n)
# class Countdown:
#     def __init__(self,start,stop):
#         self.start=start
#         self.stop=stop
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.start<self.stop:
#             raise StopIteration
#         value=self.start
#         self.start-=1
#         return value
# c=Countdown(5,1)
# for n in c:
#     print(n)
# class Fibonacci:
#     def __init__(self,n):
#         self.a=0
#         self.b=1
#         self.count=0
#         self.n=n
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.count>=self.n:
#             raise StopIteration
#         value=self.a
#         self.a,self.b=self.b,self.a+self.b
#         self.count+=1
#         return value
# f1=Fibonacci(8)
# for i in f1:
#     print(i)
# class List_iter:
#     def __init__(self,l):
#         self.l=l
#         self.index=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         while self.index<len(self.l):
#             i=self.index
#             self.index+=1
#             if self.l[i]%2==0:
#                 return self.l[i]
#         else:
#             raise StopIteration
# l1=List_iter([1,2,3,4,5,6,7,8])
# for i in l1:
#     if  not None:
#         print(i)
# class Vowels:
#     def __init__(self,s):
#         self.s=s
#         self.index=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         while self.index<len(self.s):
#             v=self.index
#             self.index+=1
#             if self.s[v] in "aeiouAeIOU":
#                 return self.s[v]
#
#
#         else:
#             raise StopIteration
# v1=Vowels("Kalynai")
# # for i in v1:
# #     print(i)
#
# class Highest:
#     def __init__(self,l):
#         self.l=l
#         self.index=0
#         self.high=float('-inf')
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.index<len(self.l):
#             v=self.index
#             self.index+=1
#             if self.l[v]>self.high:
#                 self.high=self.l[v]
#             return self.high
#         else:
#             raise StopIteration
# h1=Highest([7,5,3,8,6,9,2,10])
# for i in h1:
#     print(i)










