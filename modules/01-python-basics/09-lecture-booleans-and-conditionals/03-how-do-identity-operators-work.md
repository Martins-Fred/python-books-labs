# How Do Identity Operators Work?

[Website](https://www.freecodecamp.org/learn/python-v9/lecture-booleans-and-conditionals/how-do-identity-operators-work) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lecture-booleans-and-conditionals/6ae891b5e0a2c49d738f1062.md)

# Lesson

In Python, variables are names that refer to specific pieces of data stored in memory, which are called objects. Identity operators check whether two operands refer to the same object in memory, rather than just comparing their values. The `is` operator returns `True` if they do, and `False` otherwise. The `is not` operator returns the opposite result.

Identity differs from equality: `==` and `!=` compare values, while `is` and `is not` compare object identity. Use equality operators when comparing number or string values.

`None` represents the absence of a value. It is the only value of the `NoneType` data type.

Three objects you can check with identity operators are `None`, `True`, and `False`. Each is a singleton, meaning there is exactly one object for each.

## Checking for `None`

You can use `is None` to check whether a value is missing, or `is not None` to check whether it is present:

```python
response = None

print(response is None) # True
print(response is not None) # False
```

`None` is falsy, but it is not the same object as `False`. For example, a response could be `True` for yes, `False` for no, or `None` if no answer has been given:

```python
response = False

if response is None:
    print('No answer yet')
else:
    print('An answer was given') # An answer was given
```

Using `if not response` instead would treat both `False` and `None` alike. The identity check distinguishes a negative answer from a missing answer.

## Checking for `True` and `False`

You can also use identity to check specifically for the boolean objects:

```python
response = False

print(response is True) # False
print(response is False) # True
print(response is not None) # True
```

These checks ask whether `response` is exactly `True`, `False`, or an object other than `None`. They do not simply test truthiness.

For ordinary boolean flags, use direct truth tests such as `if is_ready` or `if not is_ready`. Use `is True` or `is False` when you specifically need to distinguish a boolean object from other possible values, as with a response that can also be `None`.

# Knowledge checks

## Prompt

What does the `is` operator check?

## Choices

Whether two values have the same type.

### Explanation

Identity concerns a particular object, not just its type or value.

---

Whether two operands refer to the same object.

---

Whether two values are equal.

### Explanation

Identity concerns a particular object, not just its type or value.

---

Whether both operands are truthy.

### Explanation

Identity concerns a particular object, not just its type or value.

## Video Solution

2

## Prompt

What will the following code output?

```python
response = False

print(response is False)
print(response is not None)
```

## Choices

`True` followed by `False`.

### Explanation

`response` is the `False` object, which is different from `None`.

---

`False` followed by `True`.

### Explanation

`response` is the `False` object, which is different from `None`.

---

`True` followed by `True`.

---

`False` followed by `False`.

### Explanation

`response` is the `False` object, which is different from `None`.

## Video Solution

3

## Prompt

A variable named `response` contains `True` for yes, `False` for no, or `None` for no answer. Which condition checks only for a missing answer?

## Choices

`response is None`

---

`not response`

### Explanation

Both `False` and `None` are falsy, but only `None` represents a missing answer.

---

`response is False`

### Explanation

Both `False` and `None` are falsy, but only `None` represents a missing answer.

---

`response is not None`

### Explanation

Both `False` and `None` are falsy, but only `None` represents a missing answer.

## Video Solution

1
