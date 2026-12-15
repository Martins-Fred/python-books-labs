# Debug an ISBN Validator

[Website](https://www.freecodecamp.org/learn/python-v9/lab-isbn-validator/debug-an-isbn-validator) · [Completed code](../solution.py)

# Lesson

The ISBN (International Standard Book Number) is a unique identifier assigned to commercial books. It is either 10 or 13 characters long. The last character is a check digit, which is calculated from the digits before it, known as the main digits.

Camperbot has tried to build their own ISBN validator. However, they have made a few mistakes along the way.

In this lab, you will fix the existing code and make it function properly.

Expected behavior:
When the user runs the program, it will show the prompt `Enter ISBN and length: `. The user can enter the ISBN code they want to validate in `ISBN,length` format. Enter the ISBN without hyphens, followed by a comma and its length (`10` or `13`).

Example inputs:
`1530051126,10` for ISBN-10 codes.
`9781530051120,13` for ISBN-13 codes.

How to find the check digit:

- The main digits are the first 9 digits of an ISBN-10 code, or the first 12 digits of an ISBN-13 code. They must all be numbers.
- The last character is the given check digit. The expected check digit is calculated from the main digits, and the ISBN code is valid only if the two match.
- For example, in the ISBN-10 code `1530051126`, the main digits are `153005112` and the given check digit is `6`. In the ISBN-13 code `9781530051120`, the main digits are `978153005112` and the given check digit is `0`.
- You don't have to know the detailed calculation logic in this lab. The functions `calculate_check_digit_10` and `calculate_check_digit_13` will take care of the calculation and return the expected check digit as a string.
- The check digit for ISBN-10 codes can be a number from `0` to `9` or an uppercase letter `X`. 
- The check digit for ISBN-13 codes can be a number from `0` to `9`. 

**Objective:** Fulfill the user stories below and get all the tests to pass to complete the lab.

**User Stories:**

1. You should fix the `IndentationError` in the current code.
1. Even if the user does not enter comma-separated values, the program should handle the `IndexError` without crashing.
1. When the user does not enter comma-separated values, they should see the message `Enter comma-separated values.` in the console, and the program should terminate.
1. Even if the user enters a non-numeric value for the length, the program should handle the `ValueError` without crashing.
1. When the user enters a non-numeric value for the length, they should see the message `Length must be a number.` in the console, and the program should terminate.
1. You should fix the off-by-one error in the `validate_isbn` function.
1. You should fix the `TypeError` in the current code that occurs when the user enters a valid ISBN code.
1. You should fix the `IndexError` in the current code when the user enters a valid ISBN code.
1. Even if the user enters an incorrect ISBN code with non-numeric characters in the main digits, the program should handle the `ValueError` that occurs without crashing.
1. When the user enters an incorrect ISBN code with non-numeric characters in the main digits, they should see the message `Invalid character was found.` in the console.
1. When the user enters `1530051126,10`, they should see the message `Valid ISBN Code.`
1. When the user enters `9781530051120,13`, they should see the message `Valid ISBN Code.`

**Important**: you will need to comment out the `main()` call in the global space for the tests to run properly.

When you complete the project, the user should see the following messages depending on the values they enter.

| ISBN Code | Length | Message | Example input |
|-----------|--------|---------| ------------- |
| Valid | Valid | `Valid ISBN Code.` | `1530051126,10` |
| Invalid Number | Valid | `Invalid ISBN Code.` | `1530051125,10` |
| Does not match specified length or left blank | Valid | `ISBN-10 code should be 10 digits long.` or `ISBN-13 code should be 13 digits long.`, depending on the length they entered. | `9781530051120,10` or `1530051126,13` |
| Contains non-numeric characters in the main digits | Valid | `Invalid character was found.` | `15-0051126,10` |
| Any | Invalid Number | `Length should be 10 or 13.` | `1530051126,9` |
| Any | Contains non-numeric characters or left blank | `Length must be a number.` | `1530051125,A` |
| Not comma-separated | Not comma-separated | `Enter comma-separated values.` | `1530051125` |

You can use the following values to test your code manually if you would like.

Example inputs for valid ISBN-10 codes:
`1530051126,10`
`9971502100,10`
`080442957X,10`

Example inputs for valid ISBN-13 codes:
`9781530051120,13`
`9781947172104,13`

## Code source

Published solution. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lab-isbn-validator/686b9720ee1d032bd77a480a.md).
