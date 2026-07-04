# 6. Use filter() to remove all vowels from a string and print the final string.
s="Hello"
vowels="aeiouAEIOU"
result=list(filter(lambda x:x not in vowels,s))
print("".join(result))
