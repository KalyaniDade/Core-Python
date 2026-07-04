# Given a list of sales records, in a single chained pipeline: filter out records with
# quantity 0, map each to compute total = price × quantity, then use reduce to find the
# grand total revenue.
sales = [
 {"item": "Pen", "price": 10, "qty": 5},
 {"item": "Bag", "price": 500, "qty": 0},
 {"item": "Book", "price": 120, "qty": 3},
 {"item": "Eraser", "price": 5, "qty": 10},
 ]
from functools import reduce
k=reduce(lambda x,y:x+y,list(map(lambda x:x["price"]*x["qty"],list(filter(lambda x:x["qty"]>0,sales)))))
print(k)