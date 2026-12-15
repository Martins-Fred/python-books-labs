# Object-Oriented Programming Quiz

[Website](https://www.freecodecamp.org/learn/python-v9/quiz-object-oriented-programming/quiz-object-oriented-programming) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/quiz-object-oriented-programming/67f4131db7777346b1b3dc6f.md)

# Lesson

To pass the quiz, you must correctly answer at least 18 of the 20 questions below.

# Quiz practice

## Question set

### Question

#### Prompt

What serves as the blueprint for creating objects?

#### Other choices

Functions

---

Variables

---

Loops

#### Answer

Classes

### Question

#### Prompt

Which module does Python use to implement abstract classes?

#### Other choices

`Time`

---

`xyz`

---

`Random`

#### Answer

`abc`

### Question

#### Prompt

What defines the data and behaviors of an object?

#### Other choices

Functions and classes.

---

Variables and loops.

---

Seeders and databases.

#### Answer

Attributes and methods.

### Question

#### Prompt

What is single inheritance?

#### Other choices

A child class inheriting attributes and methods from a single function.

---

A child class inheriting attributes and methods from multiple functions.

---

A child class inheriting attributes and methods from multiple classes.

#### Answer

A child class inheriting attributes and methods from a single class.

### Question

#### Prompt

Which of the following is NOT one of the key principles of object-oriented programming?

#### Other choices

Encapsulation

---

Inheritance

---

Abstraction

#### Answer

Don't repeat yourself (DRY)

### Question

#### Prompt

What is the difference between prefixing attributes and methods with a double underscore and single underscore?

#### Other choices

Single underscore hides the attribute completely; double underscore makes it readable only inside methods.

---

Single underscore means private; double underscore means protected.

---

Single underscore makes them public; double underscore makes them static.

#### Answer

Single underscore is just a convention for internal use; double underscore triggers name mangling to prevent accidental attribute and method overriding.

### Question

#### Prompt

Which OOP concept lets you hide complex implementation details and only shows the essential features of an object or system?

#### Other choices

Inheritance

---

Polymorphism

---

Encapsulation

#### Answer

Abstraction

### Question

#### Prompt

Which decorator do you use to create a setter?

#### Other choices

`@<property_name>.creator`

---

`@<method_name>.creater`

---

`@<method_name>.creator`

#### Answer

`@<property_name>.setter`

### Question

#### Prompt

Which OOP concept lets you hide the internal state of the object behind a set of public methods and attributes that act like doors?

#### Other choices

Polymorphism

---

Abstraction

---

Single inheritance

#### Answer

Encapsulation

### Question

#### Prompt

What is a getter?

#### Other choices

A method that updates or changes the value of an attribute.

---

A method that deletes an attribute from an object.

---

A method that creates a new attribute in an object.

#### Answer

A method that retrieves or returns the value of an attribute.

### Question

#### Prompt

What is a setter?

#### Other choices

A method that retrieves the value of an attribute.

---

A method that deletes the value of an attribute.

---

A method that deletes an attribute from an object.

#### Answer

A method that sets or updates the value of an attribute.

### Question

#### Prompt

What lets you delete a value you set and get with a setter and getter?

#### Other choices

Remover

---

Eraser

---

Delayer

#### Answer

Deleter

### Question

#### Prompt

What promotes code reuse, provides clear hierarchies, and allows customization of behavior without rewriting everything?

#### Other choices

DRY

---

WET

---

Abstraction

#### Answer

Inheritance

### Question

#### Prompt

Which of these is the correct syntax of inheritance?

#### Other choices

```py
class Parent:
    pass
class Child(InheritParent):
    pass
```

---

```py
class Parent:
    pass
class Child(Inheriter):
    pass
```

---

```py
class Child:
   pass
class Parent(Parent):
   pass
```

#### Answer

```py
class Parent:
   pass
class Child(Parent):
   pass
```

### Question

#### Prompt

What connects setters and getters?

#### Other choices

Methods

---

Functions

---

Classes

#### Answer

Properties

### Question

#### Prompt

What is the process by which Python internally renames an attribute prefixed with a double underscore by adding an underscore and the class name as a prefix?

#### Other choices

Name Mingling

---

Polymorphism

---

Abstraction

#### Answer

Name Mangling

### Question

#### Prompt

Which function lets you invoke a method from a parent inside a child class?

#### Other choices

`constructor()`

---

`__init__()`

---

`property()`

#### Answer

`super()`

### Question

#### Prompt

Which of the following statements best describes polymorphism in OOP?

#### Other choices

It allows a class to have multiple constructors with different attributes and methods.

---

It allows a class to inherit attributes and methods from another class.

---

It allows creating objects with the `class` keyword.

#### Answer

It allows different classes to use the same method name while performing different actions when called.

### Question

#### Prompt

Why does Python mangle the name of an attribute prefixed with double underscores?

#### Other choices

To make the attribute completely private and inaccessible from outside the class.

---

To improve performance by storing attributes more efficiently.

---

To automatically convert attributes into read-only properties.

#### Answer

To prevent accidental attribute and method overriding in subclasses when using inheritance.

### Question

#### Prompt

Why are properties used instead of methods for getters and setters?

#### Other choices

To make code longer and more explicit.

---

To prevent access to the value entirely.

---
To automatically log every value change.

#### Answer

To allow direct attribute-like access with dot notation for better readability.
