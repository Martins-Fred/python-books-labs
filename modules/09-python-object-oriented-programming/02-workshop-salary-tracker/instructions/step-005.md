# Step 5

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-salary-tracker/step-5) · [Completed code](../steps/step-005.py)

# Lesson

The `@property` decorator is used in Python to turn a method into a property. It is typically used to define getter methods, which are methods used to retrieve the value of an attribute:

```py
class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

p = Person('Alice')
print(p.name)  # Alice
```

Create a method named `name` with a `self` parameter and decorate it with `@property`. Inside the method, return `self._name`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-salary-tracker/68c27fa1697ceb7c578b2c9f.md).
