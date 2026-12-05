# Dynamic Programming Quiz

[Website](https://www.freecodecamp.org/learn/python-v9/quiz-dynamic-programming/quiz-dynamic-programming) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/quiz-dynamic-programming/67f413a2abe9894c52e15c6e.md)

# Lesson

To pass the quiz, you must correctly answer at least 9 of the 10 questions below.

# Quiz practice

## Question set

### Question

#### Prompt

What are the two essential properties that must be present in a problem for dynamic programming to be an effective solution approach?

#### Other choices

Fast execution time and minimal memory usage

---

Recursion capability and iterative loops

---

Sequential processing and parallel computation

#### Answer

Overlapping subproblems and optimal substructure

### Question

#### Prompt

What is the primary difference between the memoization and tabulation approaches in dynamic programming?

#### Other choices

Memoization uses hash tables while tabulation uses arrays, making it more efficient.

---

Memoization is faster but uses more memory and CPU cycles than tabulation.

---

Memoization can only solve simpler problems than tabulation.

#### Answer

Memoization is a top-down approach using recursion, while tabulation is a bottom-up approach using iteration.

### Question

#### Prompt

Why do naive recursive solutions to dynamic programming problems typically have exponential time complexity?

#### Other choices

Because they use exponential amounts of memory to store variables.

---

Because they require sorting data in exponential time.

---

Because they must check all possible permutations of the input.

#### Answer

Because each recursive call branches multiple times, causing the same subproblems to be recalculated repeatedly.

### Question

#### Prompt

What does optimal substructure mean in the context of dynamic programming?

#### Other choices

The algorithm must use the most efficient data structure available.

---

The solution must minimize both time and space complexity simultaneously.

---

The problem must have a unique, single optimal solution.

#### Answer

The optimal solution can be constructed from optimal solutions to its subproblems.

### Question

#### Prompt

When implementing memoization, what happens when a function is called with arguments that have already been computed?

#### Other choices

The function recalculates the result to ensure accuracy.

---

The function averages the old and new results for better precision.

---

An error is thrown because duplicate calculations are not allowed.

#### Answer

The cached result is returned immediately without recomputation.

### Question

#### Prompt

What is a key advantage of using tabulation instead of memoization?

#### Other choices

Tabulation always requires less memory than memoization.

---

Tabulation can solve a broader class of problems.

---

Tabulation is always easier to implement and understand.

#### Answer

Tabulation avoids recursion overhead and provides predictable sequential execution.

### Question

#### Prompt

In a bottom-up dynamic programming solution, why are base cases initialized first?

#### Other choices

To allocate memory for the data structure efficiently.

---

To prevent infinite loops in the algorithm.

---

To improve the time complexity of the algorithm.

#### Answer

To provide foundational values upon which all larger subproblems are built.

### Question

#### Prompt

How does dynamic programming transform the time complexity of problems that exhibit overlapping subproblems?

#### Other choices

From polynomial to logarithmic by dividing the problem efficiently.

---

From quadratic to linear by optimizing loop structures.

---

From linear to constant by using hash tables.

#### Answer

From exponential to polynomial by storing and reusing subproblem solutions.

### Question

#### Prompt

What trade-off does dynamic programming typically make to achieve better time complexity?

#### Other choices

It sacrifices code readability for faster execution.

---

It requires more complex algorithms that are harder to maintain.

---

It limits the size of problems that can be solved.

#### Answer

It uses additional space to store intermediate results.

### Question

#### Prompt

In which scenario would dynamic programming NOT be the appropriate algorithmic approach?

#### Other choices

When the problem requires finding an optimal solution.

---

When the problem can be broken into smaller subproblems.

---

When space complexity must be minimized.

#### Answer

When subproblems are independent and don't overlap.
