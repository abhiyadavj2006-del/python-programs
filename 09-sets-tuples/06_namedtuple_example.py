# 06_namedtuple_example.py
# Topic: Sets and Tuples - collections.namedtuple
# This program shows namedtuple: a tuple whose fields have names,
# so you can use point.x instead of point[0].

from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
Person = namedtuple("Person", ["name", "age"])

p = Point(3, 4)  # change these values to try your own input
person = Person("Asha", 20)

print("Point:", p)
print("p.x =", p.x, "| p.y =", p.y)
print("Point as a plain tuple:", tuple(p))
print("Person:", person)
print("person.name =", person.name, "| person.age =", person.age)

# Sample run:
#   $ python3 06_namedtuple_example.py
#   Output:
#   Point: Point(x=3, y=4)
#   p.x = 3 | p.y = 4
#   Point as a plain tuple: (3, 4)
#   Person: Person(name='Asha', age=20)
#   person.name = Asha | person.age = 20
