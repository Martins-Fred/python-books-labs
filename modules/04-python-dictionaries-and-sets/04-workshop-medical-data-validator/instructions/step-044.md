# Step 44

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-44) · [Completed code](../steps/step-044.py)

# Lesson

Right after the `invalid_records` variable, create a `for` loop to iterate over it. For each invalid record, print `Unexpected format '<key>: <val>' at position <index>.`. Replace `<key>`, `<val>`, and `<index>` with the current key, value, and index.

Remember that `invalid_records` is a list of keys that refer to invalid records in the current `dictionary`. You will need to take the key from `invalid_records` and look up the value in `dictionary`.

Position or `index` refers to the current dictionary in `medical_records`, defined by the outer `for` loop in the function.

Review your code so far if you need to remind yourself of the loops and variables already created.

Then, set `is_invalid` to `True`.

Feel free to test the `validate` function with invalid data to see the validation messages. 

With that, the medical validator workshop is complete.

## Code source

Published solution. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/68529fb26c581f13e901de3a.md).
