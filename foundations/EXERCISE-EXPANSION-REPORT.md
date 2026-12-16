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

---

# Round 2: harder practice (ex21-ex30)

Added: 2026-12-16. Goal: **30 exercises per episode** (+10 each, 110 new).

Same rules as round 1 (runnable alone, visible output, no blocking `input()`,
stdlib only, one commit per file). The difference: each exercise is a small
**problem** that combines several ideas, not a one-concept drill. Use only
concepts taught up to that episode's lesson (earlier episodes are fair game).
If a task needs one small tool the lesson doesn't show (e.g. `round()`, `len()`,
`.replace()`, `.count()`, `random`, `parametrize`), use it and explain it in a
one-line `#` comment. Never use ideas from a *later* episode.

## Episode 01 - setup-and-first-script (round 2: ex21-ex30)

Lesson focus: print(), comments, variables, f-strings, basic math.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_receipt_printout.py | print + math | Print a 3-item shop receipt with item prices and a computed total. |
| 22 | ex22_seconds_in_week.py | chained math | Compute seconds in a week step by step (days, hours, minutes) and print each step. |
| 23 | ex23_rectangle_report.py | variables + math | Given width and height, print area and perimeter with labels. |
| 24 | ex24_ascii_banner.py | string repetition | Print a banner using `"=" * 30` above and below a centered-looking title line. |
| 25 | ex25_temperature_convert.py | formula | Convert 37 C to Fahrenheit with `c * 9 / 5 + 32` and print both values. |
| 26 | ex26_split_the_bill.py | division | Split a restaurant bill (with 10% tip) between 4 friends; print each share. |
| 27 | ex27_age_in_days.py | math + f-string | From an age in years, print approx age in months, days and hours. |
| 28 | ex28_find_the_bugs.py | debugging | Program with 3 commented-out broken lines and their fixed versions below; fixed ones run. |
| 29 | ex29_business_card.py | layout | Print a 5-line business card (name, role, email, phone, city) using variables. |
| 30 | ex30_mini_story.py | variables + f-strings | Fill a 4-sentence story from 5 variables (name, place, animal, food, number). |

## Episode 02 - variables-and-types (round 2: ex21-ex30)

Lesson focus: strings and methods, int/float/bool, conversion, f-strings.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_clean_username.py | strip + lower | Turn `"  AnIkEt_D  "` into a clean lowercase username and print before/after. |
| 22 | ex22_quote_card.py | escapes + methods | Print a quote with its author on a new tabbed line using `\n`, `\t`, quotes inside quotes and `.title()`. |
| 23 | ex23_email_builder.py | methods + f-string | Build `first.last@school.edu` from messy-case names. |
| 24 | ex24_price_with_gst.py | float math | Price + 18% GST, print price, tax and total (round to 2 places with `round()`). |
| 25 | ex25_text_numbers_total.py | conversion | Add `"12"`, `"7"` and `"3.5"` correctly (convert first) and print the total and its type. |
| 26 | ex26_minutes_to_hours.py | // and % | Convert 135 minutes to `2 h 15 min` using `//` and `%`. |
| 27 | ex27_bmi_calculator.py | formula + round | Compute BMI from weight (kg) and height (m), print rounded to 1 decimal. |
| 28 | ex28_password_rules.py | bool expressions | Check a password is 8+ chars and not all lowercase; print each check as True/False. |
| 29 | ex29_file_name_title.py | removesuffix + replace | Turn `"monthly_sales_report.txt"` into `"Monthly Sales Report"` (drop `.txt`, `_` to space, title case). |
| 30 | ex30_profile_card.py | combine all | Print a profile card using str, int, float and bool variables with labels. |

## Episode 03 - lists (round 2: ex21-ex30)

Lesson focus: create, index, change, add, remove, sort, len.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_guest_list_changes.py | add/remove | Invite 3 guests, one cancels, replace them, then add 2 more; print list after each step. |
| 22 | ex22_shrink_guest_list.py | pop + del | Only 2 seats left: pop guests until 2 remain (print each apology), then empty the list. |
| 23 | ex23_places_to_visit.py | sort vs sorted | Show original, sorted copy, reversed copy, original again, then sort permanently. |
| 24 | ex24_playlist_reorder.py | insert + remove | Move a song from the end to the front of a playlist using pop and insert. |
| 25 | ex25_top_three_scores.py | sort + slice | Sort scores high to low and print the top 3. |
| 26 | ex26_first_last_middle.py | indexing | Print the first, last and middle item of a 7-item list using len(). |
| 27 | ex27_swap_items.py | index assignment | Swap the first and last items of a list and print before/after. |
| 28 | ex28_count_and_index.py | count + index | Use `.count()` and `.index()` on a list with a repeated item. |
| 29 | ex29_shopping_trip.py | combine methods | Build a list, cross off (remove) 2 bought items, add 1, sort, print remaining count. |
| 30 | ex30_list_summary.py | combine all | Print a summary of a list: length, first, last, sorted version and a copy with one item removed. |

## Episode 04 - list-operations (round 2: ex21-ex30)

Lesson focus: for loops, range, min/max/sum, slices, comprehensions, tuples.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_multiplication_table.py | loop + range | Print the 7 times table from 7 x 1 to 7 x 10. |
| 22 | ex22_average_score.py | sum + len | Print average, highest and lowest of a score list (average to 1 decimal). |
| 23 | ex23_cubes.py | comprehension | Make cubes of 1-10 with a comprehension; print the list and its sum. |
| 24 | ex24_odd_numbers_sum.py | range step | Sum all odd numbers from 1 to 99 using range with a step. |
| 25 | ex25_running_total.py | loop accumulator | Loop over daily steps and print the running total after each day. |
| 26 | ex26_menu_tuple.py | tuple + loop | Store 5 dishes in a tuple, print them, then "replace" 2 by reassigning a new tuple. |
| 27 | ex27_slice_pages.py | slices | From a list of 10 items print the first 3, middle 3 and last 3. |
| 28 | ex28_name_lengths.py | comprehension | Build a list of name lengths from a list of names and print pairs with a loop. |
| 29 | ex29_countdown_list.py | range negative step | Build a list counting down from 10 to 0 by 2 with range(10, -1, -2). |
| 30 | ex30_grade_stats.py | combine all | From marks for 8 students print count, average, top 3 (slice) and how many >= 40 (comprehension + len). |

## Episode 05 - conditionals (round 2: ex21-ex30)

Lesson focus: comparisons, if/elif/else, and/or/not, in, empty-list checks.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_grade_letter.py | elif chain | Convert 5 marks (loop) to letters A/B/C/D/F and print each. |
| 22 | ex22_leap_year.py | and/or | Check 4 years for leap year (div by 4, not 100 unless 400) and print results. |
| 23 | ex23_fizzbuzz.py | loop + if | Classic FizzBuzz for 1-20. |
| 24 | ex24_login_check.py | in + == | Check a username exists in a list and the password matches; print the right message. |
| 25 | ex25_largest_of_three.py | comparisons | Find the largest of three numbers with if/elif (no max()). |
| 26 | ex26_shipping_cost.py | elif ranges | Shipping cost by weight band, free if order total > 500; print for 3 orders. |
| 27 | ex27_alien_points.py | if on strings | For each alien color in a list print points earned (green 5, yellow 10, red 15). |
| 28 | ex28_username_taken.py | case-insensitive in | Check new usernames against current users ignoring case. |
| 29 | ex29_ordinal_numbers.py | elif + f-string | Print 1st, 2nd, 3rd, 4th ... 9th for numbers 1-9. |
| 30 | ex30_ride_eligibility.py | combine all | For 4 riders (age, height) decide allowed / allowed with adult / not allowed. |

## Episode 06 - dictionaries (round 2: ex21-ex30)

Lesson focus: create, access, add/change/delete, get, loops, nesting.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_glossary.py | loop items | 5 programming words and meanings; print them neatly. |
| 22 | ex22_word_counter.py | counting with get | Count how often each word appears in a sentence using a dict. |
| 23 | ex23_rivers.py | items + sorted | 3 rivers and their countries: print sentences, then only rivers, then only countries sorted. |
| 24 | ex24_poll_check.py | in + list | Given who took a poll, thank takers and invite others from a list of people. |
| 25 | ex25_inventory_update.py | modify values | Shop inventory: sell some items, restock one, remove a sold-out one; print after each step. |
| 26 | ex26_student_report.py | dict of lists | Each student maps to a list of marks; print each average. |
| 27 | ex27_cities_info.py | dict of dicts | 3 cities with country, population, fact; print a formatted block for each. |
| 28 | ex28_favorite_numbers.py | dict with lists | Each person has a list of favorite numbers; print them. |
| 29 | ex29_phonebook_lookup.py | get default | Look up 3 names (one missing) with get and a "not found" message. |
| 30 | ex30_letter_frequency.py | combine all | Count letters in a word (ignore case), print the letters in sorted order with counts. |

## Episode 07 - input-and-while-loops (round 2: ex21-ex30)

Lesson focus: input() (simulated), int(), while, break, continue, flags, lists in loops.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_guess_the_number.py | while + break | Simulated guesses with "too high/too low" hints until correct; print attempts used. |
| 22 | ex22_movie_tickets.py | loop + elif | Simulated ages; print ticket price for each until "quit", then the total. |
| 23 | ex23_sandwich_orders.py | while + pop | Move sandwich orders to finished list, removing all "pastrami" first (sold out). |
| 24 | ex24_dream_vacation_poll.py | fill dict | Simulated poll of 3 people filling a dict; print results. |
| 25 | ex25_atm_withdraw.py | flag + checks | Simulated withdrawals against a balance; refuse if too much; stop at "quit". |
| 26 | ex26_number_stats.py | sentinel | Read simulated numbers until -1; print count, sum, max and average. |
| 27 | ex27_password_attempts.py | max attempts | Allow 3 simulated password attempts, lock out after 3 wrong. |
| 28 | ex28_collatz_steps.py | while math | Count Collatz steps for n = 6 (even: n // 2, odd: 3n + 1) printing each value. |
| 29 | ex29_menu_loop.py | menu program | Simulated menu choices (add/show/quit) managing a to-do list. |
| 30 | ex30_quiz_game.py | combine all | 4 questions with simulated answers; count correct and print the final score. |

## Episode 08 - functions (round 2: ex21-ex30)

Lesson focus: def, parameters, return, defaults, keyword args, lists, *args, **kwargs.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_city_country.py | return string | `city_country("santiago", "chile")` returns `"Santiago, Chile"`; call it 3 times. |
| 22 | ex22_make_album.py | optional arg + dict | Return an album dict with optional track count; print 3 albums. |
| 23 | ex23_is_palindrome.py | return bool | Check 4 words for palindromes (ignore case). |
| 24 | ex24_grade_function.py | if inside function | `get_grade(marks)` returns a letter; use it over a list. |
| 25 | ex25_temperature_functions.py | two functions | c_to_f and f_to_c; print a small conversion table with a loop. |
| 26 | ex26_sandwich_args.py | *args | `make_sandwich(*items)` prints a summary; call with 1, 2 and 4 items. |
| 27 | ex27_car_kwargs.py | **kwargs | `make_car(maker, model, **options)` returns a dict; print it. |
| 28 | ex28_list_stats_function.py | return several values | Return min, max, average of a list as a tuple and unpack it. |
| 29 | ex29_message_sender.py | modify vs copy | Send messages from one list to another; run once with a copy, once with the original. |
| 30 | ex30_mini_calculator.py | combine all | add/subtract/multiply/divide functions plus `calculate(a, op, b)` that picks one; run 5 sums. |

## Episode 09 - classes (round 2: ex21-ex30)

Lesson focus: classes, __init__, methods, attributes, inheritance.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_restaurant_served.py | update attribute | Restaurant with number_served; methods to set and increment; print after each. |
| 22 | ex22_login_attempts.py | counter attribute | User with login_attempts, increment and reset methods. |
| 23 | ex23_ice_cream_stand.py | inheritance | IceCreamStand(Restaurant) adds a flavors list and a method to show them. |
| 24 | ex24_admin_privileges.py | composition | Admin user has a Privileges object with a show method. |
| 25 | ex25_battery_upgrade.py | composition + method | ElectricCar with Battery; upgrade battery and show range before/after. |
| 26 | ex26_library_book.py | state | Book with checked_out flag; check_out/return methods refuse invalid actions. |
| 27 | ex27_point_distance.py | methods with math | Point(x, y) with distance_to(other) using ** 0.5. |
| 28 | ex28_inventory_class.py | dict attribute | Inventory class: add, remove, show items with quantities. |
| 29 | ex29_lottery.py | random module | Draw 4 random items from a list of numbers/letters with random.choice and print the ticket. |
| 30 | ex30_game_character.py | combine all | Character with health/attack; Warrior and Mage subclasses; simulate 3 rounds. |

## Episode 10 - files-and-exceptions (round 2: ex21-ex30)

Lesson focus: read/write files, pathlib, try/except/else/finally, JSON.
Files created by these exercises must not be committed.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_guest_book.py | append lines | Append 3 simulated guest names to a file, then read and print it. |
| 22 | ex22_count_lines_words.py | read + split | Write a short text file, then print its line and word counts. |
| 23 | ex23_replace_word.py | read + replace | Read text, replace a word, write to a new file, print both versions. |
| 24 | ex24_addition_safe.py | ValueError | Add pairs of simulated inputs; print an error for non-numbers instead of crashing. |
| 25 | ex25_cats_and_dogs.py | FileNotFoundError | Read 2 files where one is missing; print contents or a friendly message. |
| 26 | ex26_silent_fail.py | pass in except | Same as ex25 but skip the missing file silently with pass. |
| 27 | ex27_common_words.py | count in text | Count how often "the" appears in a text using lower() and count(). |
| 28 | ex28_favorite_number_json.py | json dump/load | Save a favorite number to JSON, load it back and print it. |
| 29 | ex29_user_profile_json.py | json dict | Save a profile dict to JSON, load it, update one key, save again and print. |
| 30 | ex30_high_scores.py | combine all | Keep high scores in JSON: load (or start empty), add a score, keep top 3, save, print. |

## Episode 11 - testing (round 2: ex21-ex30)

Lesson focus: assert, test functions, pytest, testing classes, pytest.raises.
Each file self-contained, runs as a script and with `python3 -m pytest <file>`.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_test_city_country.py | test function | Test `city_country` with and without population. |
| 22 | ex22_test_employee_raise.py | test class | Employee class with give_raise (default and custom); 2 tests. |
| 23 | ex23_test_palindrome.py | test bool function | Palindrome function tested with 4 cases incl. empty string and mixed case. |
| 24 | ex24_test_grade_function.py | boundary values | Test get_grade at boundaries (39/40, 59/60, 89/90). |
| 25 | ex25_test_word_counter.py | test dict result | Word counter function tested for counts and ignored case. |
| 26 | ex26_test_bank_account.py | class + errors | Deposit/withdraw tests incl. ValueError for overdraw. |
| 27 | ex27_test_shopping_cart_total.py | float result | Cart total test using round() for float comparison. |
| 28 | ex28_test_parametrize.py | pytest.mark.parametrize | One test run with 4 input/expected pairs (script mode loops the pairs). |
| 29 | ex29_test_fixture.py | pytest fixture | Fixture creates a fresh object for 2 tests (script mode calls the helper directly). |
| 30 | ex30_test_full_feature.py | combine all | Small to-do class with add/complete/remaining and 4 tests covering it. |
