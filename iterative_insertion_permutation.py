"""
Written by: SMIDA Houcine L. (2025)

Iterative insertion permutation algorithm.

Program: generate permutations using the iterative insertion
permutation algorithm.

The elements of the array must be distinct.

The elements can be integers, characters, words, or sentences.

If sentences are to be treated as individual elements,
they must be enclosed in double quotes (" ").

Examples:
    1 2 3 4
    A B C D
    Blue Green Red Yellow
    "Drink more water" "Get regular exercise" "Sleep better"
"""

# ================================================================
# Begin iterative insertion permutation algorithm
# ================================================================
def INSERTPERMUT(A):
    # Start with the empty permutation.
    Tab: list[list] = [[]]
    # Insert each element into every possible position.
    for element in A:
        TempPerm = []
        for P in Tab:
            for i in range(len(P) + 1):
                # Insert element at position i in permutation P from Tab.
                TempPerm.append(P[:i] + [element] + P[i:])
        Tab = TempPerm
    return Tab
# ================================================================
# End iterative insertion permutation algorithm
# ================================================================

# ================================================================
# Display the purpose of the program
# ================================================================
print("Iterative insertion permutation")
print("Written by: SMIDA Houcine L. (2025)")
print()

# ================================================================
# Read the elements entered by the user
# ================================================================
def read_elements(input_text):
    parsed_elements = []
    current = ""
    quoted = False
    # Spaces separate the elements.
    # Spaces inside " " are part of the current element.
    # The double quotes " " themselves are not part of the element.
    for character in input_text:
        # A double quote " marks the beginning or the end
        # of an element containing spaces.
        if character == '"':
            quoted = not quoted
        # A space separates elements only when it is outside " ".
        elif character.isspace() and quoted == False:
            if current:
                parsed_elements.append(current)
                current = ""
        # All other characters are added to the current element.
        else:
            current = current + character
    # Check for an unclosed pair of double quotes.
    if quoted == True:
        print("\nError: invalid double quotes.")
        exit()
    # Add the last element.
    if current:
        parsed_elements.append(current)
    return parsed_elements

# ================================================================
# Ask the user to enter the elements of the array
# ================================================================
# Spaces separate the elements.
# Spaces inside double quotes (" ") do not separate the elements.
# Double quotes (" ") are used only as delimiters.
values = input(
    "Enter the elements separated by spaces "
    '(use double quotes for sentences): '
)

# ================================================================
# Check the input
# ================================================================
# Check if the input contains at least one element.
if len(values.strip()) == 0:
    print("\nError: the array must contain at least one element.")
    exit()

# ================================================================
# Check the number of elements
# ================================================================
# Read the elements entered by the user.
elements = read_elements(values)
# Count the number of elements.
number_of_elements = len(elements)
# The number of elements must not exceed 10.
if number_of_elements > 10:
    print("\nError: the number of elements must not exceed 10.")
    exit()

# ================================================================
# Check that the elements are distinct
# ================================================================
# set(elements) contains only distinct elements.
# If its length differs from the original number of elements,
# at least two elements are identical.
if len(set(elements)) != number_of_elements:
    print("\nError: all elements must be distinct.")
    exit()

# ================================================================
# Check whether all elements are integers
# ================================================================
# Assume that all elements are integers.
all_integers = True
# Check each element by trying to convert it to an integer.
for item in elements:
    try:
        int(item)
    except ValueError:
        # The element is not an integer.
        all_integers = False
        break

# ================================================================
# Create the permutation array
# ================================================================
# Use the parsed elements as the permutation array.
TabToPerm = elements

# ================================================================
# Display the input array
# ================================================================
# If all elements are integers, display them as integers.
if all_integers:
    print(
        "\nInput array:",
        [int(element) for element in TabToPerm],
    )
# Otherwise, display the elements as strings.
else:
    print(f"\nInput array: {TabToPerm}")

# ================================================================
# Convert integer elements from strings to integers
# ================================================================
# If all elements are integers, convert them from strings to integers.
# For example: ['1', '2', '3'] becomes [1, 2, 3].
if all_integers:
    TabToPerm = [int(element) for element in TabToPerm]

# ================================================================
# Display the number of elements and the number of permutations
# ================================================================
# The number of permutations is equal to n!.
# Calculate n! by multiplying all integers from 1 to n.
number_of_permutations = 1
for factor in range(1, number_of_elements + 1):
    number_of_permutations = number_of_permutations * factor
# Display the total number of elements in the array.
print(f"\nNumber of elements: n = {number_of_elements}")
# Display the total number of permutations.
print(
    f"Number of permutations: "
    f"{number_of_elements}! = {number_of_permutations}"
)

# ================================================================
# Generate and display all the permutations
# ================================================================
# INSERTPERMUT() generates and returns all permutations according to
# the iterative insertion permutation algorithm.
print("\nPermutations generated by insertion:")
TabPerm = INSERTPERMUT(TabToPerm)
for p in TabPerm:
    print(p)