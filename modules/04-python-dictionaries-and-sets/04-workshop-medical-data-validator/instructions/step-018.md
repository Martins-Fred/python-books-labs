# Step 18

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-18) · [Completed code](../steps/step-018.py)

# Lesson

The `keys()` method returns a view object containing all the keys from a dictionary:

```py
person = {
   'name': 'John',
   'age': 33
}

print(person.keys()) # dict_keys(['name', 'age'])
```

Inside your `for` loop, after the first `if` statement, create an `if` statement that runs when the set of keys from the current dictionary is different from `key_set`. This is to ensure that no missing or invalid keys are present in the dictionary.

Within the new `if` statement, print `Invalid format: <dictionary> at position <index> has missing and/or invalid keys.` (where `<dictionary>` and `<index>` should be replaced by the dictionary and index at the current iteration) and set `is_invalid` to `True`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/6846b0048f71fc4efd786b42.md).
