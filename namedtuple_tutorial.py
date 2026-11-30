# Python Tutorial: Namedtuple - When and Why Should You Use Namedtuples?

from collections import namedtuple

# 1. Create a namedtuple type
Person = namedtuple("Person", ["name", "age", "city"])

# 2. Create instances (objects) of that type
person1 = Person("Alex", 20, "Colombo")
person2 = Person("Sara", 25, "Kandy")

# 3. Access values using field names (much clearer than indexes)
print("Name:", person1.name)
print("Age:", person1.age)
print("City:", person1.city)

# 4. You can still access values using indexes, like a normal tuple
print("First value:", person1[0])

# 5. Namedtuples are immutable: you cannot directly change their fields
# The following line would raise an AttributeError if uncommented:
# person1.age = 21

# 6. Create a modified copy using _replace()
person1_updated = person1._replace(age=21)
print("Updated person:", person1_updated)

# 7. Loop through the values
for value in person2:
    print(value)

# 8. Convert a namedtuple into a dictionary
print("As a dictionary:", person1._asdict())

# 9. Why use namedtuple?
# - Makes code easier to read (person1.name instead of person1[0])
# - Lightweight compared with a typical class
# - Keeps data immutable
# - Useful for records with a fixed set of fields

# Example: storing a student record
Student = namedtuple("Student", ["student_id", "name", "grade"])
student = Student(101, "Sam", "A")

print(f"\nStudent: {student.name}, Grade: {student.grade}")
