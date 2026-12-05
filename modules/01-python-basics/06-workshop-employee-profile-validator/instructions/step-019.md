# Step 19

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-employee-profile-validator/step-19) · [Completed code](../steps/step-019.py)

# Lesson

You might also need to check how a string ends. Python provides the `.endswith()` method for this. It returns `True` if the string ends with the given suffix and `False` if the string does not end with the given suffix.

Here's an example:

```python
code = 'EMP-001'
print(code.endswith('EMP')) # False
print(code.endswith('001')) # True
```

Create a variable `ends_with_com` that checks if `clean_email` ends with `.com`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-employee-profile-validator/6a86be3e8cc29e9ae239e70a.md).
