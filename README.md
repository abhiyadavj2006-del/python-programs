# Python Programs — BTech CSE 2nd Year

55 beginner-friendly Python programs covering the topics a BTech CSE 2nd-year student needs: basics, loops and patterns, strings, lists and dictionaries, functions and recursion, OOP, file handling, and basic DSA. Every program is complete, runnable, and uses only the Python standard library — no packages to install.

## How to run

You need Python 3 (any recent version). From inside a topic folder, run any program with:

```bash
python3 <file-name>.py
```

Example:

```bash
cd 01-basics
python3 04_even_odd.py
```

Most programs use a fixed demo value so they run without typing anything. To try your own input, open the file and change the value marked with the comment `# change this value to try your own input`. The only program that asks for input is `01-basics/02_input_output.py` — run it and type your name and age when asked.

## Programs

### 01-basics/ — Basics (10)

1. `01-basics/01_hello_world.py` — Print a greeting and your name
2. `01-basics/02_input_output.py` — Take name and age as input, print a greeting
3. `01-basics/03_arithmetic.py` — Add, subtract, multiply, divide and modulo of two numbers
4. `01-basics/04_even_odd.py` — Check if a number is even or odd
5. `01-basics/05_leap_year.py` — Check if a year is a leap year
6. `01-basics/06_largest_of_three.py` — Largest of three numbers
7. `01-basics/07_simple_interest.py` — Simple interest calculator
8. `01-basics/08_temperature_converter.py` — Celsius to Fahrenheit and back
9. `01-basics/09_swap_two_numbers.py` — Swap two numbers, with and without a temp variable
10. `01-basics/10_factorial.py` — Factorial using a loop

### 02-loops-patterns/ — Loops and Patterns (8)

11. `02-loops-patterns/01_star_patterns.py` — Right triangle, pyramid and diamond star patterns
12. `02-loops-patterns/02_multiplication_table.py` — Multiplication table of a number
13. `02-loops-patterns/03_prime_check.py` — Check if a number is prime
14. `02-loops-patterns/04_fibonacci_series.py` — First n Fibonacci numbers
15. `02-loops-patterns/05_palindrome_number.py` — Check if a number reads the same backwards
16. `02-loops-patterns/06_armstrong_number.py` — Check if a number is an Armstrong number
17. `02-loops-patterns/07_sum_of_digits.py` — Sum of digits of a number
18. `02-loops-patterns/08_reverse_number.py` — Reverse the digits of a number

### 03-strings/ — Strings (7)

19. `03-strings/01_palindrome_string.py` — Check if a string is a palindrome
20. `03-strings/02_vowel_count.py` — Count vowels and consonants in a string
21. `03-strings/03_anagram_check.py` — Check if two strings are anagrams
22. `03-strings/04_word_count.py` — Count words in a sentence
23. `03-strings/05_reverse_string.py` — Reverse a string (slicing and loop)
24. `03-strings/06_remove_duplicates.py` — Remove duplicate characters, keeping order
25. `03-strings/07_case_toggle.py` — Toggle upper/lower case of each character

### 04-lists-dicts/ — Lists and Dictionaries (8)

26. `04-lists-dicts/01_list_max_min.py` — Largest and smallest in a list without max()/min()
27. `04-lists-dicts/02_sort_without_sort.py` — Sort a list without using sort()
28. `04-lists-dicts/03_linear_search.py` — Linear search in a list
29. `04-lists-dicts/04_binary_search.py` — Binary search in a sorted list
30. `04-lists-dicts/05_matrix_add.py` — Add two matrices
31. `04-lists-dicts/06_matrix_multiply.py` — Multiply two matrices
32. `04-lists-dicts/07_dict_word_frequency.py` — Word frequency counter using a dict
33. `04-lists-dicts/08_set_operations.py` — Set operations plus list comprehension examples

### 05-functions-recursion/ — Functions and Recursion (7)

34. `05-functions-recursion/01_recursion_factorial.py` — Factorial using recursion
35. `05-functions-recursion/02_recursion_fibonacci.py` — Fibonacci using recursion
36. `05-functions-recursion/03_gcd_lcm.py` — GCD (Euclid's algorithm) and LCM
37. `05-functions-recursion/04_tower_of_hanoi.py` — Tower of Hanoi for 3 disks
38. `05-functions-recursion/05_lambda_map_filter.py` — Lambda with map() and filter()
39. `05-functions-recursion/06_decorators_intro.py` — A simple decorator (logging + timing)
40. `05-functions-recursion/07_args_kwargs.py` — *args and **kwargs examples

### 06-oop/ — Object-Oriented Programming (6)

41. `06-oop/01_class_student.py` — Student class with marks and grade
42. `06-oop/02_inheritance.py` — Inheritance (Vehicle → Car/Bike)
43. `06-oop/03_polymorphism.py` — Same method, different behaviour per class
44. `06-oop/04_encapsulation.py` — Private attributes with getters and setters
45. `06-oop/05_bank_account.py` — BankAccount: deposit, withdraw, show balance
46. `06-oop/06_library_book.py` — Book/Library: add, issue, return, list books

### 07-file-handling/ — File Handling (4)

47. `07-file-handling/01_read_write_file.py` — Write lines to a file, then read them back
48. `07-file-handling/02_word_count_from_file.py` — Count words, lines and characters in a file
49. `07-file-handling/03_csv_read_write.py` — Write and read student records (CSV)
50. `07-file-handling/04_json_save_load.py` — Save a dict to JSON and load it back

### 08-dsa/ — Data Structures and Algorithms (5)

51. `08-dsa/01_stack.py` — Stack using a list (push, pop, peek)
52. `08-dsa/02_queue.py` — Queue using collections.deque
53. `08-dsa/03_linked_list.py` — Singly linked list (insert, display, search, delete)
54. `08-dsa/04_bubble_sort.py` — Bubble sort
55. `08-dsa/05_quick_sort.py` — Quick sort (recursive)

## Notes

- Every file has a short header comment explaining what it does, and a sample run (real output) in a comment at the bottom.
- The file-handling programs create their own sample data files (`sample.txt`, `sample_text.txt`, `students.csv`, `data.json`) inside `07-file-handling/` when you run them — that is expected.
- All 55 programs were run and verified with Python 3.12.
