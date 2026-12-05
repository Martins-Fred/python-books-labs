# Step 42

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-email-simulator/step-42) · [Completed code](../steps/step-042.py)

# Lesson

Before integrating timestamps into the email system, practice working with datetime formatting. The `datetime.datetime.now()` function gives the current date and time, and you can use the `strftime()` method to format it in different ways.

Here's how `strftime()` works with format codes:

```python
now = datetime.datetime.now()
print(now.strftime("%Y-%m-%d"))  # Output: 2024-03-15 (year-month-day with - separator)
```

The format codes like `%Y` (year), `%m` (month), `%d` (day) tell `strftime()` what to include, and you can add separators like `-` between them.

At the bottom of your code, create a variable called `current_time` and assign it `datetime.datetime.now()`. Then use `strftime()` to print the time in hours:minutes:seconds format using `:` as the separator. 

Use these format codes: `%H` for hours (24-hour format), `%M` for minutes, and `%S` for seconds.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-email-simulator/685d2fd1f309b9191f257c55.md).
