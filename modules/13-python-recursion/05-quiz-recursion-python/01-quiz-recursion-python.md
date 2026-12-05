# Recursion Quiz

[Website](https://www.freecodecamp.org/learn/python-v9/quiz-recursion-python/quiz-recursion-python) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/quiz-recursion-python/f0b22197f53b2e630a538090.md)

# Lesson

To pass the quiz, you must correctly answer at least 9 of the 10 questions below.

# Quiz practice

## Question set

### Question

#### Prompt

What is recursion in programming?

#### Other choices

A method of sorting lists.

---

A loop that never ends.

---

A function that returns `None`.

#### Answer

A process in which a function calls itself.

### Question

#### Prompt

Which of the following is an example of recursion?

#### Other choices

```py
def factorial(n):
    result = 1
    while n > 0:
        result *= n
        n -= 1
    return result
```

---

```py
def factorial(n):
    numbers = [number for number in range(1, n + 1)]
    result = 1
    for number in numbers:
        result *= number
    return result
```

---

```py
def factorial(n):
    result = 1
    for number in range(n, 0, -1):
        result *= number
    return result
```

#### Answer

```py
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
```

### Question

#### Prompt

What will the following function return?

```py
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)

sum_numbers(3)
```

#### Other choices

3

---

0

---

1

#### Answer

6

### Question

#### Prompt

How many times will the `mystery` function be called?

```py
def mystery(n):
    if n <= 1:
        return 1
    return mystery(n - 2)

mystery(5)
```

#### Other choices

2

---

5

---

4

#### Answer

3

### Question

#### Prompt

Which of the following is true about recursion?

#### Other choices

It should never have a base case.

---

It should only be used for the Fibonacci sequence.

---

It should only be used for factorials.

#### Answer

It should always have a base case.

### Question

#### Prompt

Which of the following options would be an appropriate base case for the given example?

```py
def count_down_to_zero(number):
    # Base case goes here.

    print(number)
    count_down_to_zero(number - 1)
```

#### Other choices

```py
if number > 0:
    return
```

---

```py
if number != 0:
    return
```

---

```py
if number == 0:
    return
```

#### Answer

```py
if number < 0:
    return
```

### Question

#### Prompt

Why must recursion have a base case?

#### Other choices

To ensure the function always has a return value.

---

To reduce the number of function calls.

---

To ensure all recursive calls are executed in the correct order.

#### Answer

To provide a way for the function to stop making recursive calls and avoid a `RecursionError`.

### Question

#### Prompt

What will this recursive function do?

```py
def repeat_string(string):
    return string + repeat_string(string)
```

#### Other choices

Return the string twice.

---

Return `None`.

---

Create an empty string.

#### Answer

Raise a `RecursionError`.

### Question

#### Prompt

What is a call stack?

#### Other choices

A list of function calls that have been executed.

---

A list of values that were returned by a function.

---

A special function used to call a function exactly three times.

#### Answer

A data structure that keeps track of function calls and their execution order.

### Question

#### Prompt

What does this recursive function do?

```py
def change_string(string):
    if string == "":
        return ""
    return change_string(string[1:]) + string[0]
```

#### Other choices

Duplicates a string.

---

Removes vowels.

---

Removes spaces.

#### Answer

Reverses a string.
