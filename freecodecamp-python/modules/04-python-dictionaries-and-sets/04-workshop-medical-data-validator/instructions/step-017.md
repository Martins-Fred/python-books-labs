# Step 17

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-17) · [Completed code](../steps/step-017.py)

# Lesson

As you learned in a previous lesson, a set is an unordered collection of unique elements:

```py
integers = set([3, 5, 1, 2, 1, 3, 4])
print(integers) # {1, 2, 3, 4, 5}
```

You're going to use a set to ensure that each dictionary does not contain extra or misspelled keys.

Inside the `validate` function, use the `set()` constructor to create a set from the following list of keys that each dictionary should have: `['patient_id', 'age', 'gender', 'diagnosis', 'medications', 'last_visit_id']`. Assign the set to a variable named `key_set`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/6846ac424529900e7327d326.md).
