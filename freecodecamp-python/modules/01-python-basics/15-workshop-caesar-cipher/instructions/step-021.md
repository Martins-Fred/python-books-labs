# Step 21

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-caesar-cipher/step-21) · [Completed code](../steps/step-021.py)

# Lesson

As you've already verified, the shift passed to encrypt the text should be a positive integer. It cannot exceed `25` (the last index of `alphabet`) though.

Add a second condition to the `if` statement that checks if `shift` is greater than `25`. Remember that the logical OR operation in Python is implemented through the `or` operator.

Also, update the returned message to `Shift must be an integer between 1 and 25.`

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-caesar-cipher/6819ca464db219ab86f37dc4.md).
