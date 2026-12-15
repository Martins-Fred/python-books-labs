# Step 10

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-employee-profile-generator/step-10) · [Completed code](../steps/step-010.py)

# Lesson

As you can see, Python raised a `TypeError: can only concatenate str (not "int") to str` because you can't concatenate a string and an integer directly.

Recall that the `str()` function returns the string version of a value:

```py
my_num = str(42)

print(type(my_num)) # <class 'str'>
```

Update your `employee_info` assignment to convert `employee_age` to a string using `str(employee_age)`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-employee-profile-generator/695ea1e55c0e619e597fc5c9.md).
