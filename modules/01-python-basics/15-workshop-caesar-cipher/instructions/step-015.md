# Step 15

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-caesar-cipher/step-15) · [Completed code](../steps/step-015.py)

# Lesson

You might have noticed that, although the message is encrypted, the uppercase characters have been left untouched. This happens because the translation table does not include uppercase letters.

To fix it, you'll need to modify the strings passed to your `str.maketrans()` call using the `upper()` method:

```py
greet = 'Hello'
print(greet.upper()) # HELLO
```

Update your `str.maketrans()` call by concatenating to each argument the uppercase version of the argument itself.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-caesar-cipher/6818fcb250f34e62cab32c39.md).
