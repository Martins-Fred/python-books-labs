# Step 5

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-5) · [Completed code](../steps/step-005.py)

# Lesson

Following the same structure you used in the previous steps, the `medical_records` list has been filled up for you with other patients' data. Feel free to take a look at it.

Next you'll start to write the function to validate the data set. Create a function named `validate` with a single parameter `data`.

You want to ensure that your data is either a list or a tuple. Therefore, within the `validate` function, declare a variable named `is_sequence` and assign it a call to `isinstance`. Pass in `data` as the first argument and a tuple containing `list` and `tuple` as the second argument.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/6842ba0086201089ea268c92.md).
