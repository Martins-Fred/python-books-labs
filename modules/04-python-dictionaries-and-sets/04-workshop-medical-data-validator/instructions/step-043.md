# Step 43

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-43) · [Completed code](../steps/step-043.py)

# Lesson

If you pass invalid data to the `validate` function, for example a list containing non-dictionary elements or dictionaries with missing and/or invalid keys, Python will raise an `AttributeError` and a `TypeError`, respectively. Feel free to verify it by modifying the `medical_records` list.

To avoid that, after setting `is_invalid` to `True`, use the `continue` keyword to skip to the next iteration in both your `if` statements.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/6852c7f62711efe79f8a4219.md).
