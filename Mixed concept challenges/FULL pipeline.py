#FULL PIPELINE: Build a mini data pipeline. Start with a list of student dictionaries
# [{name, score}]. Use filter() to keep scores >= 60, map() to add a 'grade' key ('Pass'), and
# sorted() to sort by score descending. Print the final result.
l=[{'name':'kalyani',"score":45},
   {"name":"madhu","score":30},
   {"name":"arvy","score":99},
   {"name":"mithra","score":95}]
fil=list(map(lambda x: dict(x, grade="Pass"),filter(lambda x:x["score"]>=60,l)))
print(fil)