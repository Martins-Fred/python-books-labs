# Python Basics Quiz

[Website](https://www.freecodecamp.org/learn/python-v9/quiz-python-basics/quiz-python-basics) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/quiz-python-basics/67f41242431cbf3db8ca79c7.md)

# Lesson

To pass the quiz, you must correctly answer at least 18 of the 20 questions below.

# Quiz practice

## Question set

### Question

#### Prompt

Which of the following functions is used to check if a variable matches a specific data type?

#### Other choices

`istype()`

---

`isdata()`

---

`isvariable()`

#### Answer

`isinstance()`

### Question

#### Prompt

Which of the following is NOT a form of string concatenation?

#### Other choices

```py
greeting = 'My name is '
developer = 'Jessica'

greeting += developer
```

---

```py
developer = 'Jessica'
greeting = 'My name is ' + developer + '.'
```

---

```py
developer = 'Jessica'
age = 30
greeting = 'My name is ' + developer + ' and I am ' + str(age) + ' years old.'
```

#### Answer

```py
developer = 'Jessica'
greeting = x'My name is {developer}.'
```

### Question

#### Prompt

Which of the following functions returns the number of characters in a string?

#### Other choices

`counting()`

---

`length()`

---

`iscount()`

#### Answer

`len()`

### Question

#### Prompt

What will `result` be in this example?

```py
developer = 'Naomi'

result = developer.endswith('N') # ?
```

#### Other choices

`Undefined`

---

`True`

---

`None`

#### Answer

`False`

### Question

#### Prompt

What happens when you add a float and an integer?

#### Other choices

The result will be an error message.

---

The result will be `None`.

---

The result will be an integer.

#### Answer

The result will be a float.

### Question

#### Prompt

Which of the following is the correct way to define a function?

#### Other choices

```py
def get_sum(num_1, num_2)
    return num_1 + num_2
```

---

```py
set get_sum(num_1, num_2):
    return num_1 + num_2
```

---

```py
def get_sum[num_1, num_2]:
    return num_1 + num_2
```

#### Answer

```py
def get_sum(num_1, num_2):
    return num_1 + num_2
```

### Question

#### Prompt

What will be printed to the terminal?

```py
def greet():
    pass
    
print(greet()) # ?
```

#### Other choices

`TypeError`

---

`RangeError`

---

`Null`

#### Answer

`None`

### Question

#### Prompt

Which of the following statements is false when naming variables?

#### Other choices

Variable names can only start with a letter or an underscore (`_`), not a number.

---

Variable names can contain letters (`a-z`, `A-Z`), digits (`0-9`), and underscores (`_`).

---

Variable names cannot be one of Python's reserved keywords such as `if`, `class`, or `def`.

#### Answer

Variable names must be no longer than 10 characters; otherwise, Python will raise an error.

### Question

#### Prompt

Which of the following is NOT a built-in data type in Python?

#### Other choices

`NoneType`

---

`int`

---

`float`

#### Answer

`Generic`

### Question

#### Prompt

Which of the following will return a new string with all characters converted to uppercase?

```py
developer = 'Jessica'
```

#### Other choices

```py
developer.isupper()
```

---

```py
developer.up()
```

---

```py
developer.toUpper()
```

#### Answer

```py
developer.upper()
```

### Question

#### Prompt

Which of the following functions is used to get input from a user?

#### Other choices

`read()`

---

`cout()`

---

`prompt()`

#### Answer

`input()`

### Question

#### Prompt

What will be the result for the following code?

```py
message = 'Python is fun!'

print(message[0:6])  # ?
```

#### Other choices

`Py`

---

`fun`

---

`is`

#### Answer

`Python`

### Question

#### Prompt

What does the `split()` method do?

#### Other choices

This method removes whitespace from the beginning and end of a string.

---

This method replaces part of a string with another string.

---

This method joins a collection of strings with a separator.

#### Answer

This method is used to split a string into a list of substrings.

### Question

#### Prompt

What will the following print to the terminal?

```py
example_list = ['example', 'dashed', 'name']

joined_str = ' '.join(example_list)
print(joined_str)  # ?
```

#### Other choices

`TypeError`

---

`dashed name`

---

`None`

#### Answer

`example dashed name`

### Question

#### Prompt

Which of the following methods creates a table of one-to-one character mappings for translation?

#### Other choices

`str.translations()`

---

`str.gettranslate()`

---

`str.tran()`

#### Answer

`str.maketrans()`

### Question

#### Prompt

What will be the result for the following code?

```py
int_1 = 4
int_2 = 2

print(int_1 ** int_2) # ?
```

#### Other choices

8

---

2

---

4

#### Answer

16

### Question

#### Prompt

What will be returned from the `find()` method if no substring occurrences are found in a string?

#### Other choices

-2

---

1

---

0

#### Answer

-1

### Question

#### Prompt

Which of the following methods counts how many times a substring appears in a string?

#### Other choices

`counter()`

---

`hascount()`

---

`counting()`

#### Answer

`count()`

### Question

#### Prompt

What does floor division do in Python?

#### Other choices

This operator is used to multiply two numbers and round up the result to the nearest whole number.

---

This operator is used to convert a float to an integer.

---

This operator is used to raise a number to the power of another.

#### Answer

This operator is used to divide two numbers and round down the result to the nearest whole number.

### Question

#### Prompt

Which of the following functions is used to round a number to the nearest whole integer?

#### Other choices

`floor()`

---

`ceil()`

---

`float()`

#### Answer

`round()`
