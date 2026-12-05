# Data Structures Quiz

[Website](https://www.freecodecamp.org/learn/python-v9/quiz-data-structures/quiz-data-structures) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/quiz-data-structures/67f41341453c2247fb2828f7.md)

# Lesson

To pass the quiz, you must correctly answer at least 18 of the 20 questions below.

# Quiz practice

## Question set

### Question

#### Prompt

What does Big O notation describe in algorithm analysis?

#### Other choices

The exact runtime in seconds for a specific computer.

---

The percentage of code lines executed during a run.

---

How readable the code is to other developers.

#### Answer

How the time or space grows relative to input size (an upper bound).

### Question

#### Prompt

When starting an algorithmic challenge, what is the best first step?

#### Other choices

Begin coding immediately to gain momentum.

---

Optimize for performance before you understand the problem.

---

Write unit tests only after finishing the solution.

#### Answer

Clarify the problem and constraints with examples and edge cases.

### Question

#### Prompt

What is the key difference between dynamic arrays and static arrays?

#### Other choices

Dynamic arrays store values of different types; static arrays cannot.

---

Static arrays allow duplicate values; dynamic arrays do not.

---

Dynamic arrays are faster than static arrays for every operation.

#### Answer

Dynamic arrays can grow or shrink by resizing; static arrays have a fixed size.

### Question

#### Prompt

What typically happens when you append an element to a dynamic array that is already full?

#### Other choices

The new element is discarded and the array stays the same size.

---

The oldest element is removed to make room for the new one.

---

The array is converted into a linked list automatically.

#### Answer

The array is resized to a larger block, which takes linear time for that append.

### Question

#### Prompt

Why does accessing the k-th element by index in a singly linked list take `O(n)` time?

#### Other choices

The list must be resized before any access.

---

The index is hashed and looked up in a table.

---

Nodes are stored contiguously, so shifting is required.

#### Answer

You must traverse from the head node to the k-th node one by one.

### Question

#### Prompt

Which feature does a doubly linked list have that a singly linked list does not?

#### Other choices

Random access to any index in `O(1)` time.

---

A built-in array buffer for faster iteration.

---

Automatic maintenance of the list length as a constant.

#### Answer

Pointers to both next and previous nodes enabling backward traversal.

### Question

#### Prompt

Which of the following best describes a stack?

#### Other choices

First In, First Out (`FIFO`) with removals at the front.

---

A structure where any element can be removed in `O(1)` time.

---

A circular buffer with constant-time random access.

#### Answer

Last In, First Out (`LIFO`) with `push` and `pop` at the top.

### Question

#### Prompt

Which operation removes the element at the front of a queue?

#### Other choices

`push`

---

`pop`

---

`peek`

#### Answer

`dequeue`

### Question

#### Prompt

What is the typical average-case time complexity to look up a value by key in a hash map?

#### Other choices

`O(n)` because all keys must be scanned sequentially.

---

`O(log n)` due to binary search within buckets.

---

`O(n log n)` because keys are sorted during insertion.

#### Answer

`O(1)` on average with a good hash function.

### Question

#### Prompt

Which guarantee is provided by a set data structure?

#### Other choices

Elements are stored in sorted order by default.

---

Duplicate values are allowed and kept together.

---

Elements are indexed by their insertion position.

#### Answer

It stores only unique elements (no duplicates).

### Question

#### Prompt

In a dynamic array, what is the worst-case time complexity of inserting an element at index i (not at the end)?

#### Other choices

`O(1)`

---

`O(log n)`

---

`O(1)` amortized

#### Answer

`O(n)`

### Question

#### Prompt

What is the time complexity of inserting a new node at the head of a singly linked list?

#### Other choices

`O(n)`

---

`O(log n)`

---

`O(n log n)`

#### Answer

`O(1)`

### Question

#### Prompt

Which operation is used to remove an element from a stack?

#### Other choices

`push`

---

`dequeue`

---

Insert at bottom.

#### Answer

`pop`

### Question

#### Prompt

Which of the following best describes a queue?

#### Other choices

Last In, First Out (`LIFO`) with removals at the top.

---

Random access to any index in `O(1)` time.

---

Elements are always kept in sorted order automatically.

#### Answer

First In, First Out (`FIFO`) with `enqueue` at the back and `dequeue` at the front.

### Question

#### Prompt

What is a hash collision in a hash map?

#### Other choices

When a key maps to multiple distinct values by design.

---

When two identical keys are stored in different buckets.

---

When the map runs out of memory and must be resized.

#### Answer

When two different keys produce the same hash index.

### Question

#### Prompt

How does resizing a hash map affect its memory usage?

#### Other choices

It frees memory by removing keys that were not recently accessed.

---

It has no effect because the table always keeps the same size.

---

It reduces space usage by storing keys in sorted order.

#### Answer

It requires additional space for the larger underlying table.

### Question

#### Prompt

Which statement about sets is true?

#### Other choices

Sets preserve insertion order by definition.

---

Sets allow duplicate elements and keep counts.

---

Set membership tests are `O(n log n)` on average.

#### Answer

Membership tests are typically `O(1)` on average.

### Question

#### Prompt

Which time complexity grows faster than `O(n log n)` as n becomes large?

#### Other choices

`O(n)`

---

`O(log n)`

---

`O(1)`

#### Answer

`O(n^2)`

### Question

#### Prompt

After implementing a brute-force solution, what is a good next step?

#### Other choices

Micro-optimize constant factors before measuring.

---

Discard tests and rewrite the solution from scratch.

---

Avoid considering edge cases to keep the code simple.

#### Answer

Analyze its time/space complexity and optimize identified bottlenecks.

### Question

#### Prompt

What does space complexity measure?

#### Other choices

How many CPU cores a program uses.

---

The length of a program in lines of code.

---

How long a program takes to compile.

#### Answer

How memory usage grows relative to input size.
