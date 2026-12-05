# How Do You Declare Variables and What Are Naming Conventions to Name Variables?

[Website](https://www.freecodecamp.org/learn/python-v9/lecture-understanding-variables-and-data-types/how-do-you-declare-variables-and-what-are-naming-conventions-to-name-variables) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lecture-understanding-variables-and-data-types/67fe8597975ea634042cad8f.md)

# Lesson

## Declaring Variables

In Python, variables are like labeled boxes for storing and referencing data of different types. To create a variable, write its name on the left, followed by the assignment (`=`) operator and the value you want to store on the right. Here's an example of how to create `name` and `age` variables:

```python
name = 'John Doe'
age = 25
```

In the example above, the variable `name` holds the value `'John Doe'`. This value is a string, which is a series of characters used to represent text. Strings are written with single or double quotes, for example `'Hello'` or `"Hello"`. In future lessons, you'll learn more about working with strings in Python.

## Following Naming Rules

When naming variables in Python, there are some important rules you should keep in mind:

- Variable names can only start with a letter or an underscore (`_`), not a number.
- Variable names can contain letters (`a-z`, `A-Z`), digits (`0-9`), and underscores (`_`).
- Variable names are case-sensitive: `age`, `Age`, and `AGE` are all considered unique.
- Variable names cannot be one of Python's reserved keywords such as `if`, `class`, or `def`.

If you use invalid syntax for a variable name, such as starting it with a number, your Python program will raise a `SyntaxError`:

```md
    5variable_name = 5
     ^
SyntaxError: invalid syntax
```

## Following Naming Conventions

Now let's go over some common naming conventions for variables in Python.

First, variable names should be in lowercase, with words separated by an underscore. This is called snake case:

```python
my_variable_name = 'freeCodeCamp'
```

Next, you should use descriptive names for variables. For example, if you want to save a user's age as a variable, `user_age` is better than `age` or an abbreviation like `ua`:

```python
user_age = 30
```

This way, you can easily communicate the purpose of a variable to other team members (or to your future self) in a large codebase.

Another convention is to avoid using single-letter variable names. Single-letter names are common in Python, but they should be avoided because they communicate no purpose or meaning:

```python
x = 56 # What do you mean by x?
```

## Writing Comments

The pound symbol (`#`) and the text that follows it form a comment. Comments let you add notes and explanations to your code.

In Python, comments start with a pound symbol (`#`), and the language ignores everything after the `#` symbol on that line:

```python
# This is a single-line comment
```

Multi-line comments can be created by using consecutive single-line comments:

```python
# This is a
# multi-line
# comment
```

You can use comments to explain your code, leave reminders for yourself, or clarify why a line exists. Comments are especially helpful when you're learning or working in teams.

However, you shouldn't use comments to explain what your variable names mean. Instead, the names you choose for your variables should be descriptive and communicate what they're for, and follow the other naming rules mentioned earlier to prevent syntax errors.

# Knowledge checks

## Prompt

Which of the following is the correct way to declare a variable in Python?

## Choices

`25 = age`

### Explanation

Write the variable name first, followed by the assignment operator and the value.

---

`age 25`

### Explanation

Write the variable name first, followed by the assignment operator and the value.

---

`= age 25`

### Explanation

Write the variable name first, followed by the assignment operator and the value.

---

`age = 25`

## Video Solution

4

## Prompt

Which of these is **not** a rule for naming variables?

## Choices

Variable names must start with a letter or an underscore.

### Explanation

Python treats uppercase and lowercase letters as different.

---

Variable names are case-insensitive.

---

Variable names cannot use Python reserved keywords.

### Explanation

Python treats uppercase and lowercase letters as different.

---

Variable names can contain letters, numbers, and underscores.

### Explanation

Python treats uppercase and lowercase letters as different.

## Video Solution

2

## Prompt

Why should you avoid using single-letter variable names?

## Choices

They do not communicate the purpose of the variable.

---

Python does not allow single-letter variable names.

### Explanation

Meaningful variable names improve readability in large codebases.

---

They increase the risk of syntax errors.

### Explanation

Meaningful variable names improve readability in large codebases.

---

They use more memory than longer variable names.

### Explanation

Meaningful variable names improve readability in large codebases.

## Video Solution

1
