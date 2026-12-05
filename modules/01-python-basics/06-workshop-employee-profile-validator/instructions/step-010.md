# Step 10

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-employee-profile-validator/step-10) · [Completed code](../steps/step-010.py)

# Lesson

The `.strip()` method removes whitespace from both ends of a string.

```python
messy = '  hello world  '
clean = messy.strip()
print(clean)  # Output: hello world
```

You can chain `.strip()` and `.title()` to remove whitespace from both ends of a string and capitalize the first letter of each word. Each method operates on the result of the previous call. Here, `.title()` operates on the string returned by `.strip()`:

```python
messy = '  hello world  '
clean = messy.strip().title()
print(clean)  # Output: Hello World
```

Update the value of `clean_name` to call `.strip()` on `messy_name` before `.title()`.

After that, print `clean_name` so that the output reads `Cleaned name: 'Sarah Davis'`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-employee-profile-validator/6a86b9e64da746838e67fb13.md).
