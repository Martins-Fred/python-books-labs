# Loops and Sequences Quiz

[Website](https://www.freecodecamp.org/learn/python-v9/quiz-loops-and-sequences/quiz-loops-and-sequences) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/quiz-loops-and-sequences/67f41268a129e63f8e071736.md)

# Lesson

To pass the quiz, you must correctly answer at least 18 of the 20 questions below.

# Quiz practice

## Question set

### Question

#### Prompt

Which of the following is the correct syntax for a list?

#### Other choices

```py
cities = //'Los Angeles', 'London', 'Tokyo'\\
```

---

```py
cities = {'Los Angeles', 'London', 'Tokyo'}
```

---

```py
cities = <'Los Angeles', 'London', 'Tokyo'>
```

#### Answer

```py
cities = ['Los Angeles', 'London', 'Tokyo']
```

### Question

#### Prompt

What will be printed to the console?

```py
cities = ['Los Angeles', 'London', 'Tokyo']
print(cities[-1])
```

#### Other choices

`None`

---

`Los Angeles`

---

`London`

#### Answer

`Tokyo`

### Question

#### Prompt

What is an iterable?

#### Other choices

It is a special type of string that can hold a large number of characters.

---

It is a special type of number used to represent really large values.

---

It is a special data type mainly used in classes and special functions.

#### Answer

It is a special type of object that can be looped over one item at a time.

### Question

#### Prompt

What will the following print to the console?

```py
developer = 'Jessica'

print(list(developer))
```

#### Other choices

`'J', 'e', 's', 's', 'i', 'c', 'a'`

---

`{'J', 'e', 's', 's', 'i', 'c', 'a'}`

---

`<'J', 'e', 's', 's', 'i', 'c', 'a'>`

#### Answer

`['J', 'e', 's', 's', 'i', 'c', 'a']`

### Question

#### Prompt

Which of the following is used to get the number of elements in a list?

#### Other choices

`list()`

---

`long()`

---

`length()`

#### Answer

`len()`

### Question

#### Prompt

What happens if you try to pass in an index (either positive or negative) that is out of bounds for a list?

#### Other choices

You will receive a `SyntaxError`.

---

You will receive a `RangeError`.

---

You will receive a `TypeError`.

#### Answer

You will receive an `IndexError`.

### Question

#### Prompt

What will be printed to the console?

```py
desserts = ['Cake', 'Cookies', 'Ice Cream', 'Pie']
print(desserts[1:3])
```

#### Other choices

`['Cake', 'Cookies', 'Ice Cream', 'Pie']`

---

`['Cake', 'Cookies']`

---

`['Cake', 'Cookies', 'Cookies', 'Ice Cream']`

#### Answer

`['Cookies', 'Ice Cream']`

### Question

#### Prompt

Which of the following methods is used to add an item to the end of a list?

#### Other choices

`add()`

---

`pop()`

---

`push()`

#### Answer

`append()`

### Question

#### Prompt

What will be printed to the console?

```py
numbers = [1, 2, 3, 4, 5]
even_numbers = [6, 8, 10]

numbers.extend(even_numbers)
print(numbers)
```

#### Other choices

`[2, 3, 4, 5, 6, 8, 10]`

---

`[5, 6, 8, 10]`

---

`[1, 2, 3, 4]`

#### Answer

`[1, 2, 3, 4, 5, 6, 8, 10]`

### Question

#### Prompt

Which of the following methods is used to insert an element at a specific index in a list?

#### Other choices

`push()`

---

`add()`

---

`place()`

#### Answer

`insert()`

### Question

#### Prompt

What will be printed to the console?

```py
numbers = [1, 2, 3, 4, 5, 5, 5]
numbers.remove(5)

print(numbers)
```

#### Other choices

`[1, 2, 3, 4]`

---

`[1, 2, 3, 4, 5, 5, 5]`

---

`[1, 2, 3, 4, 5]`

#### Answer

`[1, 2, 3, 4, 5, 5]`

### Question

#### Prompt

Which of the following methods is used to empty a list?

#### Other choices

`pop()`

---

`empty()`

---

`remove()`

#### Answer

`clear()`

### Question

#### Prompt

What is a tuple?

#### Other choices

It is a mutable data type of a random sequence of values.

---

It is a special data type used to represent large numbers.

---

It is a method used to add elements to a list.

#### Answer

It is an immutable ordered sequence of values.

### Question

#### Prompt

Which of the following is the correct way to unpack items from a tuple?

#### Other choices

```py
developer = ('Alice', 34, 'Rust Developer')
(name, age, job) <= developer
```

---

```py
developer = ('Alice', 34, 'Rust Developer')
<<name, age, job>> = developer
```

---

```py
developer = ('Alice', 34, 'Rust Developer')
name, age, job == developer
```

#### Answer

```py
developer = ('Alice', 34, 'Rust Developer')
name, age, job = developer
```

### Question

#### Prompt

What will be the result of the following code?

```py
developer = ('Jane Doe', 23, 'Python Developer')
del developer[1]
```

#### Other choices

It will produce a `RangeError`.

---

Nothing will happen.

---

It will create an infinite loop.

#### Answer

It will produce a `TypeError`.

### Question

#### Prompt

What will be the result for the following code?

```py
programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')
programming_languages.index('Python', 3)
```

#### Other choices

`2`

---

`6`

---

`0`

#### Answer

`5`

### Question

#### Prompt

Which of the following functions is used to create a new list of the sorted values?

#### Other choices

`has_sort()`

---

`sort()`

---

`is_sorted()`

#### Answer

`sorted()`

### Question

#### Prompt

Which of the following is the correct way to use a `for` loop?

#### Other choices

```py
programming_languages = ['Rust', 'Java', 'Python', 'C++']

for language in programming_languages [
    print(language)
]
```

---

```py
programming_languages = ['Rust', 'Java', 'Python', 'C++']

for language of programming_languages:
    print(language)
```

---

```py
programming_languages = ['Rust', 'Java', 'Python', 'C++']

for language in programming_languages {
    print(language)
}
```

#### Answer

```py
programming_languages = ['Rust', 'Java', 'Python', 'C++']

for language in programming_languages:
    print(language)
```

### Question

#### Prompt

Which of the following functions is used to generate a sequence of integers?

#### Other choices

`for()`

---

`int()`

---

`sequence()`

#### Answer

`range()`

### Question

#### Prompt

Which of the following functions is used to iterate over multiple iterables in parallel?

#### Other choices

`enumerate()`

---

`filter()`

---

`reduce()`

#### Answer

`zip()`
