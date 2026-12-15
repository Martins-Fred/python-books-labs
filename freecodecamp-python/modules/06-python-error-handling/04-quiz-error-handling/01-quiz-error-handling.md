# Error Handling Quiz

[Website](https://www.freecodecamp.org/learn/python-v9/quiz-error-handling/quiz-error-handling) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/quiz-error-handling/67f412eaf6e68343aab8ea81.md)

# Lesson

To pass the quiz, you must correctly answer at least 9 of the 10 questions below.

# Quiz practice

## Question set

### Question

#### Prompt

What will be the output of this code?

  ```py
try:
    print(22 / 0)
except ZeroDivisionError:
    print("You can't divide by zero!")
  ```

#### Other choices

`22`

---

`10`

---

`0`

#### Answer

`You can't divide by zero!`

### Question

#### Prompt

Which module of the Python standard library lets you debug your code in an interactive way?

#### Other choices

`abc`

---

`numpy`

---

`debugpy`

#### Answer

`pdb`

### Question

#### Prompt

Which exception does Python raise when you try to use a method or attribute that does not exist for that type?

#### Other choices

`SyntaxError`

---

`AttributeBug`

---

`SyntaxBug`

#### Answer

`AttributeError`

### Question

#### Prompt

Which Python function can you insert around various points in your code so you can see the values of variables while debugging?

#### Other choices

`len()`

---

`console()`

---

`log()`

#### Answer

`print()`

### Question

#### Prompt

Which statement lets you manually raise an exception? 

#### Other choices

`if`

---

`throw`

---

`from`

#### Answer

`raise`

### Question

#### Prompt

Which error will the code `print("Hello world"` raise in your Python code?

#### Other choices

It would not raise any error.

---

`ValueError`

---

`NameError`

#### Answer

`SyntaxError`

### Question

#### Prompt

What does `try...except` let you do in Python?

#### Other choices

It provides a way to test your code interactively.

---

It lets you write mathematical expressions.

---

It speeds up testing.

#### Answer

It lets you execute a block of code that might raise an exception.

### Question

#### Prompt

Which object lets you access the exception itself for better debugging and direct printing of the error message?

#### Other choices

Debugger Object

---

Traceback Object

---

BugFinder Object

#### Answer

Exception Object

### Question

#### Prompt

Which of the following optional clauses can be added to a `try...except` statement?

#### Other choices

`if` and `else`

---

`elif` and `if`

---

`else` and `elif`

#### Answer

`else` and `finally`

### Question

#### Prompt

Which block of a `try` statement runs whether an error occurs or not?

#### Other choices

`else`

---

`except`

---

`try`

#### Answer

`finally`
