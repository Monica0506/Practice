print("========= number =======")
# in java, variables are name of the storage location
# in python, variables is named reference

count = 100
count_type = type(count)
print(f"the count :{count} and type:{count_type}")
result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)


print("=======string====")
# METHODS : uppercase() lowe() title() find() replace()

course = "AI Python Fullstack"
result = type(course)
print(f"the result (1): {result}")

result = course.title()
print(f"the results (2):{result}")

result = course.upper()
print(f"the results (3):{result}")

result = course.replace("Fullstack", "MasterClass")
print(f"the results (4):{result}")
print(course)


print("=======boolean====")
