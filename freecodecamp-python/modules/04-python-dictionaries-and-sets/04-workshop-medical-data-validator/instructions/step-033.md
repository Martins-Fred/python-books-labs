# Step 33

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-33) · [Completed code](../steps/step-033.py)

# Lesson

Recall that `is` and `is not` compare object identity. Here, `None` represents the absence of a diagnosis, so use `diagnosis is None` to check for that specific object. A general falsiness check would also match values such as `0` and `False`, which are not valid diagnoses.

Now add a key `diagnosis` to the `constraints` dictionary. For its value, write an expression that checks that `diagnosis` is either an instance of `str` or is `None`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/685118ddcad14fa5d62faaef.md).
