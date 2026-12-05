# Step 4

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-employee-profile-validator/step-4) · [Completed code](../steps/step-004.py)

# Lesson

Now that you know the position of `@` in the email, you can extract the username, which is placed before the `@` sign.

In the previous workshop, you extracted a portion of a string using slicing. As a reminder, the syntax is:

```python
text = 'hello world'
print(text[:5])  # hello
```

Use slicing on `email` to extract everything before `at_position`, and store the result in a variable named `username`.

Then print `username` so that the output reads `Username: alice.johnson`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-employee-profile-validator/69e20a0451c7a3ef189514d3.md).
