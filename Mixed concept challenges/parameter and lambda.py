#Q1. PARAMETERS + LAMBDA: Write a function apply_operation(a, b, op) where op is a
# lambda. Call it with operations for add, subtract, and multiply
# def apply_operation(a,b,op):
#     if op=="+":
#         return a+b
#     elif op=="-":
#         return a-b
#     elif op=="*":
#         return a*b
# res=apply_operation(10,20,"*")
# print(res)
# Function that accepts a lambda function
def apply_operation(a,b,op):
    return op(a,b)
add=lambda x, y: x+y
subtract=lambda x, y:x-y
multiply=lambda x, y:x*y
print(apply_operation(10, 5, add))
print(apply_operation(10, 5, subtract))
print(apply_operation(10, 5, multiply))


