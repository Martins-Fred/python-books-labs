# Step 14

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-employee-profile-validator/step-14) · [Completed code](../steps/step-014.py)

# Lesson

The `.replace(old, new)` method replaces every occurrence of the substring `old` with another, `new`. You can also chain it with other methods. For example:

```py
text = 'john.doe'
name = text.replace('.', ' ').title()
print(name)  # Output: John Doe
```

Replace `.` with a single space in `email_user`, and then call `.title()` on the result. Assign the result to a variable named `display_name`.

Then print `display_name` so that the output reads: `Display name: Sarah Davis`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-employee-profile-validator/69e73f4f5f986657647bbd63.md).
