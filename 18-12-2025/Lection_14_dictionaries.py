my_dict = {"Alice" : 15}
my_dict_1 = dict(Alice = 15, Bob = 20)
my_dict_2 = dict([("Alice", 15), ("Bob", 20)])
print(my_dict, my_dict_1, my_dict_2)

# empty_dict = {}
# my_list = ["Alice", "Bob", "John", "Pavel"]
# a = empty_dict.fromkeys(my_list, None)
# print(a)

name = "Sarah"
my_dict[name] = 25
print(my_dict)

my_dict.pop(name)
print(name in my_dict)


# for key, val in my_dict_1.items():
#     print(f"{key}: {val}")
#
# for val in my_dict_1.values():
#     print(val)


value = my_dict.get("Alice")
print(value)

key = my_dict_1.keys()
print(key)

value = my_dict_1.values()
print(value)

items = my_dict_1.items()
print(items)

dict_update = my_dict.update(my_dict_2)
print(my_dict_2)

my_dict.pop("Alice", None)
print(my_dict)

# my_dict.clear()

copy_dict = my_dict.copy()
copy_dict["Vlad"] = 20
print(copy_dict, my_dict)

students = {
    "Alice": {
        "age": 15, "Last_name": "Saah"},
    "Bob": {
        "age": 20, "Last_name": "Hool"},
}
print(students["Alice"]["Last_name"])