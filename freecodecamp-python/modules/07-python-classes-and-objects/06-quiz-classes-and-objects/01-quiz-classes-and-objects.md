# Classes and Objects Quiz

[Website](https://www.freecodecamp.org/learn/python-v9/quiz-classes-and-objects/quiz-classes-and-objects) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/quiz-classes-and-objects/67f413038f0f8c452c660dc5.md)

# Lesson

To pass the quiz, you must correctly answer at least 9 of the 10 questions below.

# Quiz practice

## Question set

### Question

#### Prompt

Which of the following is the correct way to define a class?

#### Other choices

```py
def className(class):
    pass
```

---

```py
self className:
    pass
```

---

```py
class className
    pass
```

#### Answer

```py
class className:
    pass
```

### Question

#### Prompt

What is the purpose of the special method `__init__`?

#### Other choices

It sets a shortcut to create an instance of a class.

---

It prevents an object from having duplicate attributes.

---

It sets the value of `self` to the current object.

#### Answer

It initializes objects' attributes upon instantiation.

### Question

#### Prompt

What is the difference between an instance attribute and a class attribute?

#### Other choices

Instance attributes define methods that can be accessed from an object; class attributes define methods that can be accessed from a class.

---

Instance attributes are set within the `__init__` method; class attributes are set within the `__class__` method.

---

Instance attributes can be directly accessed from the class; class attributes can only be accessed from an actual instance of the class.

#### Answer

Instance attributes belong to a specific object; class attributes belong to a class.

### Question

#### Prompt

Which of the following is the correct way to call the `spam` method from the `menu` object?

#### Other choices

`spam.menu()`

---

`menu[spam]`

---

`spam.menu`

#### Answer

`menu.spam()`

### Question

#### Prompt

Which of the following special methods is called under the hood when an object is printed to the console?

#### Other choices

`__print__`

---

`__log__`

---

`__string__`

#### Answer

`__str__`

### Question

#### Prompt

What is the result of the following code?

```py
class Menu:
    dish_of_the_day = "spam"

print(Menu.dish_of_the_day)
```

#### Other choices

`None`

---

`AttributeError`

---

`SyntaxError`

#### Answer

`spam`

### Question

#### Prompt

What does the `self` parameter refer to inside a method?

#### Other choices

It's a reference to the object initializer.

---

It's a reference to the module where the class is defined.

---

It's a reference to the class being used.

#### Answer

It's a reference to the instance of the class calling the method.

### Question

#### Prompt

Which of the following correctly creates an instance of a class `Person`?

#### Other choices

`Person.new()`

---

`new Person()`

---

`new Person`

#### Answer

`Person()`

### Question

#### Prompt

What will be the result of the following code?

```py
class Dog:
    def __init__(name, age):
        self.name = name
        self.age = age

dog = Dog("Pinky", 3)
print(dog.name)
```

#### Other choices

`Pinky`

---

`3`

---

`AttributeError`

#### Answer

`TypeError`

### Question

#### Prompt

Which of the following is the correct way to access the `name` attribute of the `dog` object?

#### Other choices

`dog().name`

---

`dog.name()`

---

`dog.get('name')`

#### Answer

`dog.name`
