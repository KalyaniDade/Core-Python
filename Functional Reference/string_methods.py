# Q3. Store the functions upper, lower, and title (string methods) in a dictionary. Let the user
# choose which one to apply.
s = input("Enter string: ")
method = input("Enter method (upper/lower/title): ")
d = {
    "upper": str.upper,
    "lower": str.lower,
    "title": str.title
}
print(d[method](s))
