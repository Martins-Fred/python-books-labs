# Step 18

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-employee-profile-validator/step-18) · [Completed code](../steps/step-018.py)

# Lesson

Sometimes you need to check how a string starts. Python provides a method `.startswith()` for this. It returns `True` if the string begins with a given prefix; otherwise, it returns `False`.

Here's an example:

```python
code = 'EMP-001'
print(code.startswith('EMP')) # True
print(code.startswith('001')) # False
```

Create a variable `employee_code` and assign it the string `EMP-2024-SD`. Then create a `starts_with_emp` variable that checks if `employee_code` starts with `EMP`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-employee-profile-validator/69e774b82fe0bfdb684f95b4.md).
