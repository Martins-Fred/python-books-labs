# Step 25

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-25) · [Completed code](../steps/step-025.py)

# Lesson

A regular expression, or regex, is a pattern used to match a sequence of characters in text. The `search` function from the `re` module takes a regex pattern and a string as its arguments.

It returns a corresponding match object if the pattern produces a match. Otherwise it returns `None`.

```py
import re

greeting = "Hello there!"
print(re.search('Hi', greeting)) # None
print(re.search('Hello', greeting)) # <re.Match object; span=(0, 5), match='Hello'>
```

Call `re.search` with the string `p` as the first argument and `patient_id` as the second argument. Use the `and` operator to add the function call as a second expression to the value of your `patient_id` key.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/6846ee2d4d66bda7e22362ab.md).
