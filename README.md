# InsertPermutPy

Python implementations of insertion permutation algorithms for generating all permutations of distinct elements.

## Algorithm Principle

The main idea is to generate the permutations of the first `n-1` elements and then insert the `n`-th element into every possible position of each permutation.

For example, starting with:

```text
[1]
```

inserting `2` gives:

```text
[2, 1]
[1, 2]
```

Then, inserting `3` into every possible position gives:

```text
[3, 2, 1]
[2, 3, 1]
[2, 1, 3]

[3, 1, 2]
[1, 3, 2]
[1, 2, 3]
```

Thus, all `3! = 6` permutations are generated.

For a permutation containing `k-1` elements, there are exactly `k` possible positions in which the new element can be inserted.

## Recursive Implementation

The recursive implementation is provided in:

```text
recursive_insertion_permutation.py
```

The initial development version is also included:

```text
recursive_insertion_permutation_Version_0.py
```

## Iterative Implementation

The iterative implementation uses the same insertion principle without recursion.

The iterative implementation is provided in:

```text
iterative_insertion_permutation.py
```

The initial development version is also included:

```text
iterative_insertion_permutation_Version_0.py
```

## Example

For the input:

```text
1 2 3
```

the algorithm generates:

```text
[3, 2, 1]
[2, 3, 1]
[2, 1, 3]
[3, 1, 2]
[1, 3, 2]
[1, 2, 3]
```

The number of generated permutations is:

```text
3! = 6
```

## Input Requirements

- The elements must be distinct.
- The programs accept integers, characters, words, and sentences.
- Elements containing spaces can be enclosed in double quotes.
- The current implementations limit the input to a maximum of 10 elements because the number of permutations grows factorially.

Examples:

```text
1 2 3 4
```

```text
A B C D
```

```text
Blue Green Red Yellow
```

```text
"Drink more water" "Get regular exercise" "Sleep better"
```

## Author

**SMIDA Houcine L. (2025)**
