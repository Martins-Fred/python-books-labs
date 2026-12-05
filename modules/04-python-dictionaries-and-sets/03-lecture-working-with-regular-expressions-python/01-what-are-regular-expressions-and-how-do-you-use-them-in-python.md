# What Are Regular Expressions, and How Do You Use Them in Python?

[Website](https://www.freecodecamp.org/learn/python-v9/lecture-working-with-regular-expressions-python/what-are-regular-expressions-and-how-do-you-use-them-in-python) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lecture-working-with-regular-expressions-python/6aea028b345b1e19cc5947cd.md)

# Lesson

A regular expression, or regex, is a pattern used to match a sequence of characters in text.

You have already used the `in` operator to check whether a string contains an exact substring. But there are cases in which you don't know the exact text you are looking for, only its shape. For example, you might want to check that a string starts with some letters followed by some digits, or a username is made only of allowed characters.

Regular expressions let you describe patterns like these and check whether a string matches them. They are commonly used for validating input, searching through text, and extracting pieces of information from strings.

In Python, to use regular expressions you need to import the `re` module, which is part of the standard library:

```python
import re
```

The simplest regex pattern is a literal pattern: a sequence of characters that must appear exactly as written. For example, the pattern `'cat'` matches the letters `c`, `a`, and `t`, one after the other.

To look for a pattern inside a string, you can use the `search` function from the `re` module. It takes the pattern as its first argument and the string to search as its second argument:

```python
import re

sentence = 'The cat sat on the mat.'
print(re.search('cat', sentence))
# <re.Match object; span=(4, 7), match='cat'>
```

When `re.search` finds the pattern anywhere in the string, it returns a match object. The printed match object tells you two things:

- `match='cat'` is the text that matched the pattern.

- `span=(4, 7)` is the location of the match in the string. The match starts at index `4` and ends right before index `7`.

You can also get this information from the match object with its `group` and `span` methods:

```python
import re

sentence = 'The cat sat on the mat.'
result = re.search('cat', sentence)

print(result.group()) # cat
print(result.span())  # (4, 7)
```

When the pattern is not found, `re.search` returns `None`:

```python
import re

sentence = 'The cat sat on the mat.'
print(re.search('dog', sentence)) # None
```

By default, regex matching is case sensitive. This means that the pattern `'Cat'` does not match the text `cat`:

```python
import re

sentence = 'The cat sat on the mat.'
print(re.search('Cat', sentence)) # None
```

To change how a pattern is matched, you can pass a flag as the third argument to `re.search`. The `re.IGNORECASE` flag makes the search case insensitive, so uppercase and lowercase letters are treated as the same:

```python
import re

sentence = 'The cat sat on the mat.'
print(re.search('Cat', sentence, re.IGNORECASE))
# <re.Match object; span=(4, 7), match='cat'>
```

# Knowledge checks

## Prompt

Which of the following best describes a regular expression?

## Choices

A function that converts a string to lowercase.

### Explanation

Think about what regular expressions let you describe.

---

A pattern used to match a sequence of characters in text.

---

A built-in data type for storing multiple strings.

### Explanation

Think about what regular expressions let you describe.

---

A method that splits a string into a list of words.

### Explanation

Think about what regular expressions let you describe.

## Video Solution

2

## Prompt

What does the following code print?

```python
import re

print(re.search('Code', 'freeCodeCamp'))
```

## Choices

`None`

### Explanation

The pattern `Code` appears in the string. Think about what `re.search` returns when it finds a match.

---

`True`

### Explanation

`re.search` does not return a boolean.

---

`<re.Match object; span=(4, 8), match='Code'>`

---

`Code`

### Explanation

You would need to call `.group()` on the result to get only the matched text.

## Video Solution

3

## Prompt

Which of the following calls returns a match object?

## Choices

`re.search('Python', 'I love python!')`

### Explanation

Remember that regex matching is case sensitive by default.

---

`re.search('Python', 'I love python!', re.IGNORECASE)`

---

`re.search('python', 'I love Python!')`

### Explanation

Remember that regex matching is case sensitive by default.

---

`re.search('PYTHON', 'I love Python!')`

### Explanation

Remember that regex matching is case sensitive by default.

## Video Solution

2
