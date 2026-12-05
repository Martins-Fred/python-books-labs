# Step 46

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-email-simulator/step-46) · [Completed code](../steps/step-046.py)

# Lesson

Now, show timestamps in the email listing too. Update the `__str__` method to add ` | Time: ` followed by the timestamp, formatted as `'%Y-%m-%d %H:%M'`, after the subject:

```md
[status] From: sender | Subject: subject | Time: time
```

To keep the `Time` column lined up, left-align the subject in a width of `15`. A width is only a minimum, so a longer subject would still print in full and push `Time` out of line. Slice the subject to its first `15` characters before formatting it to prevent that.

For example, an email with a short subject and one with a long subject would be:

```md
[Unread] From: Alice      | Subject: Hello           | Time: 2025-01-15 09:30
[Unread] From: Alice      | Subject: Quarterly budge | Time: 2025-01-15 09:30
```

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-email-simulator/685d53ec88a16a4643c2437b.md).
