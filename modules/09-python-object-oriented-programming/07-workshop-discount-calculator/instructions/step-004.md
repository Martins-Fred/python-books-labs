# Step 4

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-discount-calculator/step-4) · [Completed code](../steps/step-004.py)

# Lesson

In Python, a return type hint indicates the expected return type of a function or method. You do this by adding `-> return_type` after the parameter list in the method definition.

Here is an example of a method with both parameter and return type hints whose return type is `bool`:

```py
def example_method(self, value: int) -> bool:
    pass
```

Other return type hints you might use include `str`, `None`, `float` and more.

In the existing `__init__` method, add a return type hint of `None` since the `__init__` method is an initializer whose return value must be `None`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-discount-calculator/68f1196f0fedc6f6ecc9aba6.md).
