# Step 19

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-caesar-cipher/step-19) · [Completed code](../steps/step-019.py)

# Lesson

Python treats booleans as a special kind of integer: `True` behaves like `1`, and `False` behaves like `0`. This means that `isinstance()` treats Boolean values as integers:

```py
print(isinstance(True, int)) # True
print(isinstance(False, int)) # True
```

Because of this, your function currently accepts `True` and `False` as shift values.

Use the `or` operator to add a second condition to your `if` statement that checks if `shift` is a Boolean with `isinstance(shift, bool)`. This way, your function also returns `Shift must be an integer value.` when `shift` is `True` or `False`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-caesar-cipher/6ac277dce914e9fd6a0d920f.md).
