# What Are Some Common String Methods?

[Website](https://www.freecodecamp.org/learn/python-v9/lecture-introduction-to-python-strings/what-are-some-common-string-methods) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lecture-introduction-to-python-strings/6839b2ddd01ef657b6bf3b76.md)

# Lesson

A method is a function that you call on a value. To call a string method, write the string or its variable name followed by a dot and the method call. You will learn more about methods when you study classes and objects. Here are some common string methods:

- `upper()`: Returns a new string with all characters converted to uppercase.
    

```python
my_str = 'hello world'

uppercase_my_str = my_str.upper()
print(uppercase_my_str)  # HELLO WORLD
```

- `lower()`: Returns a new string with all characters converted to lowercase.
    

```python
my_str = 'Hello World'

lowercase_my_str = my_str.lower()
print(lowercase_my_str)  # hello world
```

- `strip()`: Returns a new string with the specified leading and trailing characters removed. If no argument is passed it removes leading and trailing whitespace.
    

```python
my_str = '  hello world  '

trimmed_my_str = my_str.strip()
print(trimmed_my_str)  # hello world
```

- `replace(old, new)`: Returns a new string with all occurrences of `old` replaced by `new`.
    

```python
my_str = 'hello world'

replaced_my_str = my_str.replace('hello', 'hi')
print(replaced_my_str)  # hi world
```

- `split(separator)`: Splits a string on a specified separator into a list of strings. A list groups values between square brackets. If no separator is specified, `split()` splits on whitespace.
    

```python
my_str = 'hello world'

split_words = my_str.split()
print(split_words)  # ['hello', 'world']
```

- `join()`: Joins the strings in a collection into a single string with a separator.
    

```python
my_list = ['hello', 'world']

joined_my_str = ' '.join(my_list)
print(joined_my_str)  # hello world
```

- `startswith(prefix)`: Returns a boolean indicating if a string starts with the specified prefix.
    

```python
my_str = 'hello world'

starts_with_hello = my_str.startswith('hello')
print(starts_with_hello)  # True
```

- `endswith(suffix)`: Returns a boolean indicating if a string ends with the specified suffix.
    

```python
my_str = 'hello world'

ends_with_world = my_str.endswith('world')
print(ends_with_world)  # True
```

- `find(substring)`: Returns the index of the first occurrence of `substring`, or `-1` if it doesn't find one.
    

```python
my_str = 'hello world'

world_index = my_str.find('world')
print(world_index)  # 6
```

- `count(substring)`: Returns the number of non-overlapping occurrences of a substring in a string.
    

```python
my_str = 'hello world'

o_count = my_str.count('o')
print(o_count)  # 2
```

- `capitalize()`: Returns a new string with the first character capitalized and the other characters lowercased.
    

```python
my_str = 'hello world'

capitalized_my_str = my_str.capitalize()
print(capitalized_my_str)  # Hello world
```

- `isupper()`: Returns `True` if the string contains at least one cased character and all cased characters are uppercase. Otherwise, it returns `False`.
    

```python
my_str = 'hello world'

is_all_upper = my_str.isupper()
print(is_all_upper)  # False
```

- `islower()`: Returns `True` if the string contains at least one cased character and all cased characters are lowercase. Otherwise, it returns `False`.
    

```python
my_str = 'hello world'

is_all_lower = my_str.islower()
print(is_all_lower)  # True
```

- `title()`: Returns a new string with the first letter of each word capitalized and the remaining letters lowercased.
    

```python
my_str = 'hello world'

title_case_my_str = my_str.title()
print(title_case_my_str)  # Hello World
```

# Knowledge checks

## Prompt

Which methods check if all letters in a string are uppercase and if all letters are lowercase?

## Choices

`upper()` and `lower()`

### Explanation

These methods return `True` or `False` based on letter case.

---

`isupper()` and `islower()`

---

`toupper()` and `tolower()`

### Explanation

These methods return `True` or `False` based on letter case.

---

`uppercase()` and `lowercase()`

### Explanation

These methods return `True` or `False` based on letter case.

## Video Solution

2

## Prompt

How can you replace all occurrences of one or more parts of a string with another string?

## Choices

Using the `change()` method with two arguments.

### Explanation

The method takes two arguments - what to find and what to replace it with.

---

Using the `replace()` method with old and new text.

---

Using the `modify()` function with replacement rules.

### Explanation

The method takes two arguments - what to find and what to replace it with.

---

Using the `update()` method with a mapping dictionary.

### Explanation

The method takes two arguments - what to find and what to replace it with.

## Video Solution

2

## Prompt

What does the `upper()` method do?

## Choices

Converts all characters to lowercase.

### Explanation

It changes the case but doesn't modify spacing.

---

Capitalizes only the first letter.

### Explanation

It changes the case but doesn't modify spacing.

---

Converts all characters to uppercase.

---

Removes all whitespace.

### Explanation

It changes the case but doesn't modify spacing.

## Video Solution

3
