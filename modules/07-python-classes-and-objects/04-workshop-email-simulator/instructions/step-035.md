# Step 35

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-email-simulator/step-35) · [Completed code](../steps/step-035.py)

# Lesson

When the inbox is not empty, you'll try to access the email at the given index and display it. 

Remember in the `list_emails` method, you displayed email numbers starting from 1, but list indices in Python start from 0. So, you'll need to convert the 1-based index to a 0-based index by subtracting 1.

Within the `read_email` method, subtract 1 from the `index` parameter and store it in a variable called `actual_index`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-email-simulator/688798fccea91f522d1f245e.md).
