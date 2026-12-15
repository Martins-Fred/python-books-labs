# Step 27

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-27) · [Completed code](../steps/step-027.py)

# Lesson

Regular expressions can contain special sequences consisting of a backslash (`\`) followed by a character. These sequences have a special meaning. For example, `\d` matches a decimal digit.

In Python, prefixing a string literal with `r` or `R` creates a *raw string*. Raw strings treat backslashes as literal characters rather than escape sequences, making them ideal for regular expressions.

```py
import re

book = "Fahrenheit 451"
print(re.search(r'\d', book))
# <re.Match object; span=(11, 12), match='4'>
```

After the letter `p`, `patient_id` should have a series of numbers. So, modify your regex pattern to be the raw string `r'p\d'`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/684fdb4386b473631d8e27ca.md).
