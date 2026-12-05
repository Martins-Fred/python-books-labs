# Step 6

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-caesar-cipher/step-6) · [Completed code](../steps/step-006.py)

# Lesson

The `str.maketrans()` method takes two strings of equal length and returns a translation table that maps each character of the first string to the corresponding character of the second string. Each character in the translation table is stored as a Unicode ordinal, a number that uniquely identifies the character.

```py
lower_chars = 'abc'
upper_chars = 'ABC'

table = str.maketrans(lower_chars, upper_chars)
print(table) # {97: 65, 98: 66, 99: 67}
```

You'll learn more about the type of structure returned by `str.maketrans()` later on in the curriculum. For now, create a translation table that maps the characters in `alphabet` to the characters in `shifted_alphabet` and assign it to a variable named `translation_table`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-caesar-cipher/680a7e200400089967b8b1f4.md).
