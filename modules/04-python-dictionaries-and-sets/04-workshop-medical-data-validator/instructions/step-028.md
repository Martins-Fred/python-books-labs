# Step 28

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-28) · [Completed code](../steps/step-028.py)

# Lesson

Quantifiers are used in regular expressions to specify how many times a character can be repeated. For example, the `+` character matches the previous character one or more times:

```py
import re

book = "Fahrenheit 451"
print(re.search(r'\d', book))
# <re.Match object; span=(11, 12), match='4'>

print(re.search(r'\d+', book))
# <re.Match object; span=(11, 14), match='451'>
```

So append a `+` quantifier to your regex pattern to match one or more digits.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/684fde383e4b1298310927b9.md).
