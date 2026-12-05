# Step 15

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-employee-profile-validator/step-15) · [Completed code](../steps/step-015.py)

# Lesson

You can also use `.replace()` to remove unwanted characters. For example, removing dashes from a phone number:

```py
phone = '456-147'
clean = phone.replace('-', '')
print(clean)  # Output: 456147
```

Create a variable `phone` and assign it the string `123-456-7890`. Then replace `-` with an empty string and assign the result to a variable named `phone_clean`.

Then print both so that the output reads:

```md
Phone with dashes: 123-456-7890
Phone without dashes: 1234567890
```

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-employee-profile-validator/69e75dc335b6ec9903a87d3e.md).
