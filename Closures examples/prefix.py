def prefix(x):
    def inner(y):
        return f"{x}{y}"
    return inner
mr = prefix("Mr.")
dr = prefix("Dr.")
print(mr("Ravi"))
print(dr("Kalyani"))