# Step 7

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-discount-calculator/step-7) · [Completed code](../steps/step-007.py)

# Lesson

Now you'll start building the discount system interface. Python provides a way to define abstract classes that serve as blueprints for other classes. This is done using the `ABC` class (Abstract Base Class) of the `abc` module.

At the top of your code, add the following import statement:

```py
from abc import ABC, abstractmethod
```

This imports the `ABC` class and the `abstractmethod` decorator, which you'll use to define methods that must be implemented by any concrete class that inherits from your abstract class.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-discount-calculator/68e529226b0defdff26c4a8b.md).
