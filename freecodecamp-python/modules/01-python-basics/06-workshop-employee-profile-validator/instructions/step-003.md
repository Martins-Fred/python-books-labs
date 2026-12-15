# Step 3

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-employee-profile-validator/step-3) · [Completed code](../steps/step-003.py)

# Lesson

Sometimes, you may want to find the position of a specific character inside a string. Python provides the built-in `.find()` method for this purpose. It returns an integer representing the index (position) of the first occurrence of the given substring. 

Here's an example:

```py
text = 'hello'
print(text.find('e'))  # 1
```

Now, call the `.find()` method on `email` and pass it `'@'` to find the position of the at sign in the `email` string. Assign the result to a variable named `at_position`.

Then print `at_position` so that the output reads: `Position of @: 13`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-employee-profile-validator/69e20876baed33de636b989a.md).
