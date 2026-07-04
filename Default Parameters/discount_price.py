def discount_price(price,discount=10):
    discount_pric=(discount/100)*price
    return discount_pric
price=float(input())
discount=float(input())
result=discount_price(price,discount)
print(result)