# Step 22

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-22) · [Completed code](../steps/step-022.py)

# Lesson

The `**` operator can be used to unpack the elements in a dictionary and pass them as keyword arguments in a function call:

```py
def sum(a, b, c):
    return a + b + c
nums = {'a': 2, 'b': 4, 'c': 1}

print(sum(**nums)) # 7
```

In the example above, `sum(**nums)` is equivalent to `sum(a=2, b=4, c=1)`.

At the bottom of your code, print the result of calling the `find_invalid_records` function. For its arguments, use the `**` operator to unpack `medical_records[0]`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/684ed67f4c678896445f973f.md).
