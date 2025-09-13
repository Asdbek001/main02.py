#1
nested_dict = {
    "student1": {"ism": "Asadbek", "age": 14, "grade": "b"},
    "student2": {"ism": "Azimjon", "age": 17, "grade": "a"},
    "student3": {"ism": "Muhammad ali", "age": 13, "grade": "c"},
}
a = input (print("Student1 ism:", nested_dict["student1"]["ism"]))
b = int (input(print("Student2 yosh:", nested_dict["student2"]["yosh"])))

#2
copied_dict = nested_dict.copy()
copied_dict["student1"]["ism"] = "Asadbek privet"
print("Copied dictionary:", copied_dict)

#3
key = input("Kalitni kiriting: ")
if key in nested_dict:
    print("Qiymat:", nested_dict[key])
else:
    print("Bunday kalit yo'q")

#4
a = {"student4": {"ism": "Zafar", "yosh": 33, "sinf": "C"}}
nested_dict.update(a)
print("Updated dictionary:", nested_dict)

#5
nested_dict.clear()
if not nested_dict:
    print("Dictionary bo'sh")
else:
    print("Dictionary bo'sh emas")