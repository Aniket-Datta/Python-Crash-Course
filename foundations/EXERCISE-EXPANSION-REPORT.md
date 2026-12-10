# Foundations Exercise Expansion Report

Generated: 2026-04-11
Scope: `Python-Crash-Course/foundations/*/exercises/`
Goal: **20 exercises per episode** (small, runnable `.py` files, one concept/focus each).

## Current status (analyzed)

| Episode | Lesson | Current | Target | Missing |
|---|---|---:|---:|---:|
| 01-setup-and-first-script | Lesson 01 - Set Up Python and Write Your First Script | 1 | 20 | 19 |
| 02-variables-and-types | Lesson 02 - Variables and Types | 5 | 20 | 15 |
| 03-lists | Lesson 03 - Lists: Indexing and Organizing Values | 6 | 20 | 14 |
| 04-list-operations | Lesson 04 - List Operations: Loops, Ranges, and Slices | 5 | 20 | 15 |
| 05-conditionals | Lesson 05 - Conditionals: Making Decisions | 6 | 20 | 14 |
| 06-dictionaries | Lesson 06 - Dictionaries: Key-Value Data | 6 | 20 | 14 |
| 07-input-and-while-loops | Lesson 07 - Input and While Loops | 6 | 20 | 14 |
| 08-functions | Lesson 08 - Functions | 6 | 20 | 14 |
| 09-classes | Lesson 09 - Classes | 20 | 20 | 0 |
| 10-files-and-exceptions | Lesson 10 - Files and Exceptions | 20 | 20 | 0 |
| 11-testing | Lesson 11 - Testing | 0 | 20 | 20 |
| **Total** |  | **81** | **220** | **139** |

> Note: Episodes 09 and 10 are already complete (20/20). Total new exercises to add: **139**.

## Rules to follow (consistency)

- File name pattern: `exNN_<short_topic>.py` (NN = 01..20, zero-padded).
- Keep each exercise **runnable standalone** with `python exNN_*.py` (no interactive `input()` blocking; if showing `input()`, include it as a comment and use a runnable simulated value - same pattern as Episode 07).
- One clear focus per file; print output so the result is visible.
- No new dependencies except stdlib (`pytest` only for lesson-11 testing exercises; those are run with `python -m pytest ...`).
- Keep solutions simple/beginner-friendly and match the lesson's concepts.
- Commit style (per exercise): `Add Episode XX exercise NN` (same as existing history).
- Do **not** create/move tags for exercises (tags are for lessons).

## Phone-push workflow (per exercise, from phone)

For each exercise you add on phone (one file = one commit):

```bash
cd /path/to/Python-Crash-Course
git status
git add "foundations/<episode>/exercises/exNN_name.py"
git commit -m "Add Episode XX exercise NN"
git push origin main
```

Quick verify before committing (when possible):
```bash
python "foundations/<episode>/exercises/exNN_name.py"
```
(For Episode 11 pytest-style exercises: `python -m pytest foundations/11-testing/exercises/exNN_name.py -v`)

If you batch multiple exercises in one session on phone, repeat the add+commit per file (multiple commits), then push once at the end:
```bash
git push origin main
```

## Suggested pacing (easy to do from phone)

- 5 exercises/day = ~28 days for 139 exercises.
- Suggested order: finish 01 -> 02 -> 03 -> 04 -> 05 -> 06 -> 07 -> 08 -> 11 (09/10 done).
- Do one episode at a time to keep context small.

---

## Episode 01 - setup-and-first-script (has 1, need 19 more: ex02-ex20)

Lesson focus: running Python, scripts, print(), comments, basic errors.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 02 | ex02_print_three_lines.py | multiple prints | Print 3 separate lines (name, hobby, goal). Output = 3 lines. |
| 03 | ex03_comments.py | comments | Add a `#` comment and print a message; output shows only the message. |
| 04 | ex04_print_numbers.py | print numbers | Print an integer and a float on separate lines. |
| 05 | ex05_expressions.py | simple math | Print results of `2+3`, `10-4`, `3*5` (labeled). |
| 06 | ex06_blank_line.py | blank line output | Print two lines separated by a blank line using `print()`. |
| 07 | ex07_single_vs_double_quotes.py | quote styles | Print two strings, one in single quotes in code, one in double. |
| 08 | ex08_print_with_comma.py | comma in print | Use `print("Age:", 20)` style (comma) to print label+value. |
| 09 | ex09_multiline_message.py | `\n` newline | Print 2 lines using a single string containing `\n`. |
| 10 | ex10_tab_indent_output.py | `\t` tab | Print a label and value separated by `\t`. |
| 11 | ex11_fix_typo_string.py | string syntax | Store a string in a variable and print it (no syntax error). |
| 12 | ex12_two_variables_print.py | variables + print | Define `city` and `country`, print them in one sentence. |
| 13 | ex13_order_of_lines.py | execution order | Print "start", "middle", "end" in order. |
| 14 | ex14_print_calculation_label.py | labeled calc | Compute `minutes = 24 * 60` and print with a label. |
| 15 | ex15_python_as_calculator.py | calculator | Print `(50 - 5*6) / 4` result. |
| 16 | ex16_comment_out_code.py | commented code | Include a commented-out broken line and a working print below it. |
| 17 | ex17_repeat_message.py | repetition idea (no loop needed yet) | Print the same message 3 times on 3 lines. |
| 18 | ex18_debug_missing_quote.py | fixed syntax | A correctly quoted string (exercise demonstrates the fixed form) prints OK. |
| 19 | ex19_case_sensitive_note.py | case sensitivity | Print `Print` as text and show working `print()` call (contrast in comment). |
| 20 | ex20_my_first_summary.py | combine basics | Print a 3-line "about me" summary using variables and `print()`. |

## Episode 02 - variables-and-types (has 5, need 15 more: ex06-ex20)

Existing: ex01_name_city, ex02_clean_word, ex03_age_2030, ex04_cookie_split, ex05_ready_check.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 06 | ex06_f_strings.py | f-string | Build a sentence with f-string using name and age. |
| 07 | ex07_upper_lower_title.py | string methods | Print `.upper()`, `.lower()`, `.title()` of a name. |
| 08 | ex08_strip_variants.py | lstrip/rstrip/strip | Show raw value with spaces and stripped variants. |
| 09 | ex09_remove_prefix_suffix.py | removeprefix/removesuffix | Remove `https://` and `.txt` from strings. |
| 10 | ex10_concatenation.py | + concatenation | Join first/last name with space and print. |
| 11 | ex11_integers_ops.py | int ops | Show + - * // % ** on integers. |
| 12 | ex12_floats.py | floats | Compute a float result (e.g., price * 1.2) and print. |
| 13 | ex13_int_float_mix.py | type mixing | Show `4 * 2.5` and print its type with `type()`. |
| 14 | ex14_underscores_numbers.py | numeric underscores | Use `1_000_000` and print it. |
| 15 | ex15_multiple_assignment.py | multiple assignment | Assign `x, y, z = 1, 2, 3` and print them. |
| 16 | ex16_constants.py | constant convention | Define `MAX_SPEED = 120` and print it. |
| 17 | ex17_type_conversion.py | str/int/float | Convert "42"->int, 7->str, "3.5"->float and print types/values. |
| 18 | ex18_boolean_comparisons.py | booleans | Print results of a few comparisons (`5>3`, `2==3`). |
| 19 | ex19_type_checking.py | type() | Print `type()` for str, int, float, bool. |
| 20 | ex20_full_name_message.py | combine strings+vars | Compose and print a formatted full-name message. |

## Episode 03 - lists (has 6, need 14 more: ex07-ex20)

Existing: ex01_make_list, ex02_indexing, ex03_change_and_length, ex04_add_items, ex05_remove_items, ex06_slices.

| # | File | Focus | What to do |
|---:|---|---|---|
| 07 | ex07_append_loopless.py | append basics | Start empty, append 3 items, print list. |
| 08 | ex08_insert.py | insert at index | Insert an item at position 0 and middle. |
| 09 | ex09_del_statement.py | del | Delete an element by index and print. |
| 10 | ex10_pop_last.py | pop() | Pop last item, print popped value and remaining list. |
| 11 | ex11_pop_index.py | pop(i) | Pop from position 1 and print result. |
| 12 | ex12_remove_by_value.py | remove() | Remove a value by name. |
| 13 | ex13_sort_permanent.py | sort() | Sort alphabetically; show before/after. |
| 14 | ex14_sort_reverse.py | sort(reverse=True) | Sort descending and print. |
| 15 | ex15_sorted_temporary.py | sorted() | Show original unchanged and sorted copy. |
| 16 | ex16_reverse.py | reverse() | Reverse list order and print. |
| 17 | ex17_len.py | len() | Print length of a list with a message. |
| 18 | ex18_negative_index.py | negative indexing | Access last and second-last items. |
| 19 | ex19_index_error_safe.py | avoid index error | Show safe access by checking length / using valid index (with comment). |
| 20 | ex20_copy_vs_reference.py | copy list | Show `b = a[:]` vs reference; modify copy only. |

## Episode 04 - list-operations (has 5, need 15 more: ex06-ex20)

Existing: ex01_loop_list, ex02_range_counting, ex03_build_new_list, ex04_totals, ex05_slice_and_loop.

| # | File | Focus | What to do |
|---:|---|---|---|
| 06 | ex06_loop_with_message.py | loop + f-string | Print a message for each item. |
| 07 | ex07_range_one_to_five.py | range(1,6) | Print numbers 1..5. |
| 08 | ex08_range_step.py | range step | Print even numbers using range step. |
| 09 | ex09_list_from_range.py | list(range()) | Convert range to list and print. |
| 10 | ex10_squares_loop.py | squares | Build list of squares for 1..10. |
| 11 | ex11_min_max_sum.py | min/max/sum | Print min, max, sum of a number list. |
| 12 | ex12_list_comprehension.py | comprehension | Squares using list comprehension. |
| 13 | ex13_slice_copy.py | copy with slice | Copy list via `[:]`, append to copy only. |
| 14 | ex14_slice_middle.py | middle slice | Print middle slice of a list. |
| 15 | ex15_loop_slice.py | loop over slice | Loop over first 3 items only. |
| 16 | ex16_tuple_basics.py | tuple | Create tuple, print items, show immutability in comment. |
| 17 | ex17_tuple_loop.py | loop tuple | Loop over a tuple and print. |
| 18 | ex18_tuple_reassign.py | reassign tuple var | Reassign tuple variable (allowed) and print. |
| 19 | ex19_comprehension_filter.py | comprehension + if | Even numbers from 1..20 via comprehension. |
| 20 | ex20_sum_million_style.py | range + sum | Make list 1..100 and print min/max/sum. |

## Episode 05 - conditionals (has 6, need 14 more: ex07-ex20)

Existing: ex01_compare, ex02_if_else, ex03_elif_chain, ex04_and_or_not, ex05_membership, ex06_check_list.

| # | File | Focus | What to do |
|---:|---|---|---|
| 07 | ex07_equality_strings.py | == with strings | Compare strings, show case-sensitive result. |
| 08 | ex08_inequality.py | != | Print message when value != expected. |
| 09 | ex09_numeric_comparisons.py | > < >= <= | Print several numeric comparison results. |
| 10 | ex10_if_simple.py | single if | Run block only when condition true. |
| 11 | ex11_else_block.py | if-else | Two-branch decision. |
| 12 | ex12_elif_chain_age.py | elif chain | Age groups (child/teen/adult). |
| 13 | ex13_multiple_elif.py | many elif | Ticket price by age. |
| 14 | ex14_and_condition.py | and | Check two conditions together. |
| 15 | ex15_or_condition.py | or | Check either condition. |
| 16 | ex16_not_condition.py | not / not in | Use `not` and `not in`. |
| 17 | ex17_in_list.py | in | Test item in list. |
| 18 | ex18_boolean_flag.py | flag variable | Use a boolean flag in if. |
| 19 | ex19_empty_list_check.py | truthy list | If list empty print message else loop items. |
| 20 | ex20_multiple_conditions_list.py | loop + if | Check requested toppings against available list. |

## Episode 06 - dictionaries (has 6, need 14 more: ex07-ex20)

Existing: ex01_create_access, ex02_add_update, ex03_remove, ex04_get_and_in, ex05_loop_dict, ex06_nesting.

| # | File | Focus | What to do |
|---:|---|---|---|
| 07 | ex07_access_key.py | basic access | Create dict and print specific values. |
| 08 | ex08_add_new_key.py | add key | Add a new key/value pair to dict. |
| 09 | ex09_modify_value.py | modify value | Change an existing value (e.g., position/x coordinate). |
| 10 | ex10_delete_key.py | del | Delete a key and print dict. |
| 11 | ex11_get_default.py | get() default | Access missing key with `get()` default. |
| 12 | ex12_get_missing_none.py | get() returns None | Show None when missing and no default. |
| 13 | ex13_loop_keys.py | loop keys | Loop through keys with `.keys()`. |
| 14 | ex14_loop_values.py | loop values | Loop through values with `.values()`. |
| 15 | ex15_loop_items.py | loop items | Loop `for k, v in d.items()`. |
| 16 | ex16_sorted_keys.py | sorted keys | Loop keys in sorted order. |
| 17 | ex17_set_unique_values.py | set() on values | Use `set()` to show unique values. |
| 18 | ex18_list_of_dicts.py | list of dicts | Create 3 dicts in a list and print each. |
| 19 | ex19_dict_with_list.py | dict holding list | Store a list as a value and loop it. |
| 20 | ex20_dict_of_dicts.py | nested dict | Dict of dicts (users) and print formatted info. |

## Episode 07 - input-and-while-loops (has 6, need 14 more: ex07-ex20)

Existing: ex01_input_greeting, ex02_input_numbers, ex03_while_count, ex04_while_quit, ex05_break_continue, ex06_while_list.

> Remember: keep runnable (no blocking input). Show `input()` in comments and simulate with variables/lists.

| # | File | Focus | What to do |
|---:|---|---|---|
| 07 | ex07_modulo.py | modulo operator | Show even/odd using `%`. |
| 08 | ex08_while_countdown.py | countdown loop | Count down from 5 to 1. |
| 09 | ex09_flag_variable.py | flag to stop | Use `active = True/False` flag to stop loop. |
| 10 | ex10_break_loop.py | break | Break out of `while True` on condition. |
| 11 | ex11_continue_loop.py | continue | Skip odd numbers using continue. |
| 12 | ex12_while_list_move.py | move items between lists | Move unconfirmed -> confirmed with while+pop. |
| 13 | ex13_remove_all_instances.py | remove all from list | While value in list: remove(value). |
| 14 | ex14_fill_dictionary.py | build dict in loop | Simulate polling loop filling a dict. |
| 15 | ex15_input_validation_sim.py | validate number input | Simulate invalid/valid numeric input handling. |
| 16 | ex16_while_sum.py | accumulate sum | While loop summing numbers until sentinel. |
| 17 | ex17_multiples_of_ten.py | modulo check | Simulated input; check multiple of 10. |
| 18 | ex18_parrot_echo.py | echo until quit | Simulated echo loop until 'quit'. |
| 19 | ex19_infinite_loop_guard.py | guard against infinite loop | Show counter guard and comment warning. |
| 20 | ex20_pizza_toppings.py | loop collecting list | Simulate adding toppings until 'quit', then print. |

## Episode 08 - functions (has 6, need 14 more: ex07-ex20)

Existing: ex01_define_call, ex02_parameters, ex03_return, ex04_defaults, ex05_keyword_args, ex06_small_functions.

| # | File | Focus | What to do |
|---:|---|---|---|
| 07 | ex07_positional_args.py | positional args | Function with 2 params called in order. |
| 08 | ex08_keyword_args.py | keyword args | Call function using keyword arguments. |
| 09 | ex09_default_values.py | default param | Default value used when arg omitted. |
| 10 | ex10_optional_argument.py | optional arg (empty default) | Optional middle name pattern. |
| 11 | ex11_return_dict.py | return dictionary | Build and return a dict from function. |
| 12 | ex12_return_list.py | return list | Function returns a list. |
| 13 | ex13_pass_list.py | pass list to function | Function prints/greet names from list. |
| 14 | ex14_modify_list_in_function.py | modify list | Function moves items between lists. |
| 15 | ex15_prevent_list_mod.py | pass copy | Use `list[:]` to protect original. |
| 16 | ex16_arbitrary_args.py | *args | Sum/print arbitrary numbers with *args. |
| 17 | ex17_arbitrary_kwargs.py | **kwargs | Build profile dict with **kwargs. |
| 18 | ex18_mixed_args.py | positional + *args/**kwargs | Combine arg types in one function. |
| 19 | ex19_function_in_loop.py | call in loop | Call function repeatedly over a list. |
| 20 | ex20_import_style_note.py | module-style functions | Define functions and call via a main() pattern. |

## Episode 11 - testing (has 0, need 20: ex01-ex20)

Lesson focus: assert, pytest naming/discovery, testing functions/classes, pytest.raises, independent tests.

> Each exercise should be runnable. Preferred: pure `assert`-based tests that also run as a script (`python exNN.py`) by calling the test functions at bottom OR by using asserts directly. Also pytest-compatible (functions named `test_*`). Keep self-contained (define the code under test in same file) so no import issues.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_assert_basic.py | assert basics | Define `add`, assert 2 cases, print "ok". |
| 02 | ex02_assert_failure_caught.py | assert failure | Show failing assert caught with try/except AssertionError. |
| 03 | ex03_test_function_simple.py | test_ function | Define function + `test_` function; call it to self-verify. |
| 04 | ex04_test_square.py | test math function | `square(n)` with 3 tests (positive/zero/negative). |
| 05 | ex05_test_string_function.py | test string | `get_full_name` tested for normal and mixed case. |
| 06 | ex06_multiple_test_cases.py | multiple tests | 3+ test functions in one file. |
| 07 | ex07_test_boolean_return.py | test bool | `is_even` tested for even/odd. |
| 08 | ex08_test_list_result.py | test list | Function returning list; assert equality. |
| 09 | ex09_test_dict_result.py | test dict | Function returning dict; assert keys/values. |
| 10 | ex10_test_default_args.py | defaults | Function with optional middle name; two tests. |
| 11 | ex11_test_class_instance.py | class test | Create class instance and assert attributes. |
| 12 | ex12_test_class_method.py | method behavior | Assert method return/side effect. |
| 13 | ex13_test_class_multiple.py | two tests same class | Two independent tests, fresh object each. |
| 14 | ex14_test_exception_manual.py | exception without pytest | Use try/except to assert ValueError raised. |
| 15 | ex15_test_pytest_raises.py | pytest.raises style | Use `pytest.raises` (runnable via pytest; include `if __name__ == "__main__"` guard to run with pytest.main when executed directly). |
| 16 | ex16_test_edge_cases.py | edge cases | Empty string/list/zero cases. |
| 17 | ex17_test_survey_class.py | survey-like class | Store responses and assert contents/length. |
| 18 | ex18_test_calculator.py | calculator | add/subtract/divide + divide-by-zero test. |
| 19 | ex19_test_update_attribute.py | state change | Method updates attribute; assert before/after. |
| 20 | ex20_test_suite_runner.py | mini suite | Collect test functions in a list and run them with pass/fail count (no pytest needed). |

---

## Per-exercise commit plan (copy/paste on phone)

Use this exact message pattern per file: `Add Episode XX exercise NN`.

- Ep01: ex02-ex20 (19 commits)
- Ep02: ex06-ex20 (15 commits)
- Ep03: ex07-ex20 (14 commits)
- Ep04: ex06-ex20 (15 commits)
- Ep05: ex07-ex20 (14 commits)
- Ep06: ex07-ex20 (14 commits)
- Ep07: ex07-ex20 (14 commits)
- Ep08: ex07-ex20 (14 commits)
- Ep11: ex01-ex20 (20 commits)

Example (one exercise):
```bash
git add "foundations/02-variables-and-types/exercises/ex06_f_strings.py"
git commit -m "Add Episode 02 exercise 6"
git push origin main
```

## Definition of done (per exercise)

- [ ] File named `exNN_<topic>.py` in the correct episode `exercises/` folder
- [ ] Runs without error (`python .../exNN_*.py`) or (`python -m pytest ...` for pytest-only ones)
- [ ] Prints/checks something visible (or assertions pass)
- [ ] One commit for that file, pushed to `main`

## Notes / small risks

- **Episode 01**: lesson is about setup/first script (few concepts) - exercises are intentionally small (print/comments/strings/basic math) to reach 20 without jumping ahead.
- **Episode 07**: avoid blocking `input()`; follow the existing simulated-input pattern used in ex01/ex02/ex04.
- **Episode 11**: tests must be self-contained (no missing module imports). Prefer `assert`-style tests that also work with `pytest` discovery; include a `__main__` guard where helpful.
- **Episodes 09 & 10**: already at 20/20 - no action needed.
