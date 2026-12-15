# Step 39

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-email-simulator/step-39) · [Completed code](../steps/step-039.py)

# Lesson

You should handle the case where the user tries to delete an email using an invalid index just like you did in the `read_email` method.

Within the `delete_email` method:

- Convert the 1-based `index` parameter to a 0-based index by subtracting 1 and storing it in a variable called `actual_index`.
- Create an `if` statement to check if the `actual_index` is less than 0 or greater than or equal to the length of the `self.emails` list. If it is, print the message `Invalid email number.\n` and use `return` to exit the method.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-email-simulator/68be6af1f43cc44541debe41.md).
