# Step 40

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-40) · [Completed code](../steps/step-040.py)

# Lesson

List comprehensions also accept `if` clauses to filter out items from an iterable:

```py
nums = [1, 2, 3, 4, 5, 6]
even_nums = [num for num in nums if num % 2 == 0]
print(even_nums) # [2, 4, 6]
```

Since you want to return a list containing only invalid keys, add an `if` clause to your comprehension so that each `key` is added to the list only when `value` is falsy.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/68517af94b02d6cc2bc08280.md).
