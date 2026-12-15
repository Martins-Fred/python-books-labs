# Step 33

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-email-simulator/step-33) · [Completed code](../steps/step-033.py)

# Lesson

After the empty inbox check, print the message `\nYour Emails:`. After that, iterate through all emails in the inbox using a `for` loop with enumeration. This is the syntax for enumeration with a starting number: `enumerate(iterable, start=start_number)`.

Use enumeration to number the emails starting from `1`. Use `i` (the index) and `email` (the email object) as the iteration variables.

Inside the loop, print an f-string with the iteration index right-aligned in a width of `2`, followed by a `.`, then a space and the string representation of the email object in this format:

```md
 i. string_representation
```

Where `i` is the index and `string_representation` is the representation of the email object. Right-aligning the number keeps the list lined up once the inbox has 10 or more emails.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-email-simulator/6853f4ded9f84896ff182dd8.md).
