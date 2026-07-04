def greet():
    print("Hello")
d = {
    "hi": greet,
    "hello": greet,
    "welcome": greet
}
d["hi"]()
d["hello"]()
d["welcome"]()