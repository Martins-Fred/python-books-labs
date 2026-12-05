# Step 38

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-38) · [Completed code](../steps/step-038.py)

# Lesson

It's time to use another regular expression. Similarly to what you've already done, use the `and` operator to add an expression to the current value of `constraints['last_visit_id']`.

On the right side of the `and` operator, use the `fullmatch` function from the `re` module to ensure that `last_visit_id` starts with the letter `v` (either lowercase or uppercase) followed by one or more digits. Use the raw string `r'v\d+'` for the pattern.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/68516e3c627b43de8c138ea9.md).
