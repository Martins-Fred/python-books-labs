# Step 29

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-29) · [Completed code](../steps/step-029.py)

# Lesson

Now that your regex matches the letter `p` followed by one or more digits, one last thing you need to check is that no extra characters are found in the string.

To do that you can make use of another function from the `re` module. The `fullmatch` function returns a match object when the regex pattern matches the entire string and `None` otherwise.

```py
import re

book = "Fahrenheit 451"
print(re.fullmatch(r'\d+', book)) #None

print(re.fullmatch(r'Fahrenheit \d+', book))
# <re.Match object; span=(0, 14), match='Fahrenheit 451'>
```

Replace the `search` call with a `fullmatch` call keeping the same arguments.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/684fe1be09b05ad785832546.md).
