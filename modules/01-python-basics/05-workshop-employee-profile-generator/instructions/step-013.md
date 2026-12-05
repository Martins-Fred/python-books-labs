# Step 13

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-employee-profile-generator/step-13) · [Completed code](../steps/step-013.py)

# Lesson

Concatenating many strings using `+` and converting numbers using `str()` can get messy and hard to read.

Python 3.6 introduced **f-strings** to solve this. By adding the letter `f` before the opening quote, you can put variables and expressions inside replacement fields represented by curly braces `{}`. For example:

```python
name = 'John'
print(f'Hello {name}') # Output: Hello John
```

Create a variable `employee_card` and assign it an f-string that displays `Employee:` followed by a space and the value of the `full_name` variable.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-employee-profile-generator/694bf6eb530e19a9c48c59f4.md).
