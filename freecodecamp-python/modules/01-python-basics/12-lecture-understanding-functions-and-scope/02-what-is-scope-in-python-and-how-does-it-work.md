# What Is Scope in Python and How Does It Work?

[Website](https://www.freecodecamp.org/learn/python-v9/lecture-understanding-functions-and-scope/what-is-scope-in-python-and-how-does-it-work) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lecture-understanding-functions-and-scope/67fe85a1b634a335b18ae09a.md)

# Lesson

Scope determines where you can use a variable in your code.

Python has additional scope rules. For now, focus on local and global scope.

A variable created outside a function has global scope. You can use it both inside and outside functions.

A variable created inside a function has local scope. You can only use it inside that function. Function parameters are local variables too.

Here is an example of local and global scope:

```python
tax_rate = 0.1

def calculate_tax(price):
    tax = price * tax_rate
    return tax

print(calculate_tax(50)) # 5.0
print(tax_rate) # 0.1
print(tax) # NameError: name 'tax' is not defined
```

The `tax_rate` variable is global because it is created outside the function. The `calculate_tax` function can read it, and the second `print()` call can read it too.

The `price` parameter and the `tax` variable are local to `calculate_tax`. They are available while that function runs, but not outside it. The last `print()` call raises a `NameError` because `tax` is not defined in the global scope.

Python passes arguments by assignment. When you call a function, each parameter becomes a local name that initially refers to the object supplied as its argument. Python does not automatically copy that object.

Reassigning a parameter makes that local name refer to a different object. It does not change the variable you passed to the function:

```python
def double_number(number):
    number = number * 2
    print(number) # 20

original = 10
double_number(original)
print(original) # 10
```

When `double_number(original)` is called, both `number` and `original` initially refer to the integer `10`. The assignment `number = number * 2` makes the local parameter `number` refer to `20`. The variable `original` still refers to `10`, so printing it after the function call shows that its value has not changed.

# Knowledge checks

## Prompt

Where can you use a local variable?

## Choices

Only inside the function where it was created.

---

Anywhere in the file.

### Explanation

A variable created inside a function is only available in that function.

---

Only before the function is called.

### Explanation

A variable created inside a function is only available in that function.

---

Only outside the function where it was created.

### Explanation

A variable created inside a function is only available in that function.

## Video Solution

1

## Prompt

Which variable in the following code has global scope?

```python
discount = 0.2

def apply_discount(price):
    amount = price * discount
    return price - amount
```

## Choices

`price`

### Explanation

Look for the variable created outside the function.

---

`amount`

### Explanation

Look for the variable created outside the function.

---

`discount`

---

All three variables have global scope.

### Explanation

Look for the variable created outside the function.

## Video Solution

3

## Prompt

What happens when the last line of this code runs?

```python
def greet():
    message = 'Hello!'
    print(message)

greet()
print(message)
```

## Choices

It prints `Hello!` a second time.

### Explanation

The `message` variable is local to `greet`.

---

It prints an empty string.

### Explanation

The `message` variable is local to `greet`.

---

It raises a `NameError`.

---

It changes `message` into a global variable.

### Explanation

The `message` variable is local to `greet`.

## Video Solution

3
