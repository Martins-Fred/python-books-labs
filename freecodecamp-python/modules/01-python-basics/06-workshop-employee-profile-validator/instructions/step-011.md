# Step 11

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-employee-profile-validator/step-11) · [Completed code](../steps/step-011.py)

# Lesson

The `.lower()` method converts all characters in a string to lowercase. This is useful for normalizing email addresses:

```python
upperGreet = 'HELLO WORLD'
lowerGreet = upperGreet.lower()
print(lowerGreet)  # Output: hello world
```

You can call both `.strip()` and `.lower()` on a string this way:

```python
messy = '  HELLO WORLD  '
clean = messy.strip().lower()
print(clean)  # Output: hello world
```

Create a variable `messy_email` and assign it the string `SARAH.DAVIS@COMPANY.COM` with two leading spaces and two trailing spaces.

Also, call `.strip().lower()` on `messy_email` and assign the result to a variable `clean_email`.

Then print both so that the output reads:

```md
Original email: '  SARAH.DAVIS@COMPANY.COM  '
Cleaned email: 'sarah.davis@company.com'
```

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-employee-profile-validator/69e62ce96df237884da25282.md).
