# How Does the Print Function Work?

[Website](https://www.freecodecamp.org/learn/python-v9/lecture-understanding-variables-and-data-types/how-does-the-print-function-work) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lecture-understanding-variables-and-data-types/67fe8599c83979345ff9a91a.md)

# Lesson

The terminal is the area where you can see text output from a program. Python includes `print()` as a built-in function, which means you can use it without defining it yourself. The `print()` function sends text and other values to the terminal. Let's take a closer look at how it works.

A common first program displays `Hello world!` in the terminal. You can write this program in Python with the `print` function.

To do that, you just need to put the string `Hello world!` in between the opening and closing parentheses you use to call the `print` function:

```python
print('Hello world!') # Hello world!
```

You will learn more about strings and functions in Python in future lessons. For now, just consider strings as a sequence of characters surrounded by either single (`'`) or double (`"`) quotation marks.

In the `print('Hello world!')` example, the string `'Hello world!'` is an **argument** passed to the `print` function. You can also use the `print` function to show multiple values, or arguments, at once by separating them with commas. For example:

```python
print('My favorite colors are', 'blue', 'green', 'red')

# Output: My favorite colors are blue green red
```

Python automatically adds a space between each item when you separate them with commas. This is helpful when you want to print several pieces of information together.

# Knowledge checks

## Prompt

Why does the following code print all the values on the same line with spaces?

```python
print('My favorite colors are', 'blue', 'green', 'red')
```

## Choices

Because separating values with commas in `print()` adds spaces between them.

---

Because strings are automatically joined together with no separator.

### Explanation

Review how Python formats output when multiple values are passed to `print()`.

---

Because each call to `print()` adds a space by default.

### Explanation

Review how Python formats output when multiple values are passed to `print()`.

---

Because Python automatically converts all strings to uppercase in output.

### Explanation

Review how Python formats output when multiple values are passed to `print()`.

## Video Solution

1

## Prompt

What would the output of the following code be?

```python
print('Hello', 'world!')
```

## Choices

`Hello world!`

---

`Helloworld!`

### Explanation

Think about how multiple arguments are handled in the `print()` function.

---

`Hello, world!`

### Explanation

Think about how multiple arguments are handled in the `print()` function.

---

`Hello\nworld!`

### Explanation

Think about how multiple arguments are handled in the `print()` function.

## Video Solution

1

## Prompt

What is the purpose of the quotation marks around `Hello world!` in the following code?

```python
print('Hello world!')
```

## Choices

They define a string to be printed by the `print()` function.

---

They are used to call a function named `Hello world!`.

### Explanation

Consider how Python identifies string values in code.

---

They are required only if the string contains spaces.

### Explanation

Consider how Python identifies string values in code.

---

They let Python know to print a variable named `Hello world!`.

### Explanation

Consider how Python identifies string values in code.

## Video Solution

1
