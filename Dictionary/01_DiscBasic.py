employee = {
    "name": "Manish",
    "age": 25,
    "role": "Python Developer",
    "salary": 50000
}

print(employee['name']) # Manish
# print(employee['location']) # KeyError: 'location'
print(employee.get("location")) # shows None if not available
print(employee.keys())
print(employee.values())
print(employee.items())

for key, value in employee.items():
    print(key, ":",value)