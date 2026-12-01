emp = (10,) # single element
print(type(emp))

emp = ("Manish", 25, "Python Developer")

# emp[1] = 26  # TypeError: 'tuple' object does not support item assignment
print(emp)

data = (10, [20, 30])

data[1].append(40) # The tuple itself is unchanged. But the list stored inside it is mutable
print(data)