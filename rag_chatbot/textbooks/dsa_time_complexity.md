# Data Structures and Algorithms - Chapter 1: Time Complexity Analysis

## Introduction to Algorithm Analysis

Algorithm analysis is the theoretical study of computer program performance and resource usage. The most important resource to analyze is **time complexity** - how the running time of an algorithm grows with the input size.

## Asymptotic Notation

### Big-O Notation (O)

Big-O notation describes an upper bound on the growth rate of a function. We say that f(n) = O(g(n)) if there exist constants c > 0 and n₀ such that:

```
f(n) ≤ c · g(n) for all n ≥ n₀
```

**Common Time Complexities:**

1. **O(1) - Constant Time**
   - Operations that take the same time regardless of input size
   - Examples: Array access, hash table lookup, arithmetic operations
   - Example: `int x = arr[5];`

2. **O(log n) - Logarithmic Time**
   - Algorithms that divide the problem in half each iteration
   - Examples: Binary search, operations on balanced BST
   - Example: Binary search in sorted array

3. **O(n) - Linear Time**
   - Algorithms that iterate through input once
   - Examples: Linear search, finding min/max, traversing array
   - Example: `for (int i = 0; i < n; i++) { ... }`

4. **O(n log n) - Linearithmic Time**
   - Efficient sorting algorithms
   - Examples: Merge sort, heap sort, quick sort (average case)
   - Best possible time complexity for comparison-based sorting

5. **O(n²) - Quadratic Time**
   - Algorithms with nested loops
   - Examples: Bubble sort, selection sort, insertion sort
   - Example: `for (i = 0; i < n; i++) { for (j = 0; j < n; j++) { ... } }`

6. **O(2ⁿ) - Exponential Time**
   - Algorithms that try all possible combinations
   - Examples: Recursive Fibonacci, subset generation
   - Generally impractical for large inputs

### Omega Notation (Ω)

Omega notation describes a lower bound. f(n) = Ω(g(n)) means f(n) grows at least as fast as g(n).

### Theta Notation (Θ)

Theta notation describes a tight bound. f(n) = Θ(g(n)) means f(n) grows at the same rate as g(n).

## Analyzing Algorithms

### Rules for Analysis:

1. **Drop Constants**: O(5n) = O(n), O(100) = O(1)
2. **Drop Lower Order Terms**: O(n² + n) = O(n²)
3. **Consider Worst Case**: Unless specified otherwise
4. **Nested Loops**: Multiply complexities
5. **Sequential Loops**: Add complexities, then simplify

### Example 1: Single Loop

```c
for (int i = 0; i < n; i++) {
    printf("%d", i);
}
```

**Analysis:**
- Loop runs n times
- Each iteration does O(1) work
- Total: O(n)

### Example 2: Nested Loops

```c
for (int i = 0; i < n; i++) {
    for (int j = 0; j < n; j++) {
        printf("%d %d", i, j);
    }
}
```

**Analysis:**
- Outer loop: n iterations
- Inner loop: n iterations for each outer iteration
- Total: O(n × n) = O(n²)

### Example 3: Binary Search

```c
int binarySearch(int arr[], int n, int x) {
    int left = 0, right = n - 1;
    while (left <= right) {
        int mid = (left + right) / 2;
        if (arr[mid] == x) return mid;
        if (arr[mid] < x) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}
```

**Analysis:**
- Each iteration reduces search space by half
- After k iterations, size = n/2^k
- When n/2^k = 1, we're done
- Solving: k = log₂(n)
- Total: O(log n)

## Space Complexity

Space complexity measures the amount of memory an algorithm uses. Similar notations apply:

- **O(1)**: Constant space (few variables)
- **O(n)**: Linear space (array of size n)
- **O(n²)**: Quadratic space (2D array)

### Example: Recursive Fibonacci

```c
int fib(int n) {
    if (n <= 1) return n;
    return fib(n-1) + fib(n-2);
}
```

**Time Complexity:** O(2ⁿ)
**Space Complexity:** O(n) - maximum depth of recursion tree

## Recurrence Relations

For recursive algorithms, we express time complexity using recurrence relations.

**Master Theorem** (for recurrences of form T(n) = aT(n/b) + f(n)):

1. If f(n) = O(n^c) where c < log_b(a), then T(n) = Θ(n^(log_b(a)))
2. If f(n) = Θ(n^c) where c = log_b(a), then T(n) = Θ(n^c log n)
3. If f(n) = Ω(n^c) where c > log_b(a), then T(n) = Θ(f(n))

### Example: Merge Sort

```
T(n) = 2T(n/2) + Θ(n)
```

Using Master Theorem:
- a = 2, b = 2, f(n) = n
- log₂(2) = 1, and f(n) = Θ(n¹)
- Case 2 applies: T(n) = Θ(n log n)

## Best, Average, and Worst Case

- **Best Case**: Minimum time for any input of size n
- **Average Case**: Expected time over all inputs of size n
- **Worst Case**: Maximum time for any input of size n

### Example: Quick Sort

- **Best Case**: O(n log n) - pivot always divides array evenly
- **Average Case**: O(n log n) - random pivot selection
- **Worst Case**: O(n²) - pivot is always smallest or largest element

## Amortized Analysis

Amortized analysis considers the average performance of each operation in a sequence of operations, even if a single operation might be expensive.

**Example**: Dynamic array resizing
- Most insertions: O(1)
- Occasional resize: O(n)
- Amortized cost per insertion: O(1)

## Important Tips for GATE

1. Always simplify to the dominant term
2. Recursion depth determines space complexity for recursive algorithms
3. Nested loops generally multiply time complexities
4. Sequential operations add complexities
5. Hash tables provide O(1) average case for lookup/insert/delete
6. Comparison-based sorting cannot be better than O(n log n)

---

**Reference**: Introduction to Algorithms (CLRS), 3rd Edition
**Chapter**: 3 - Growth of Functions
**Pages**: 43-62
