# Intermediate Track Exercise Report

Generated: 2026-12-19
Scope: `Python-Crash-Course/intermediate/*/exercises/`
Goal: **26 exercises** for each of Modules 01-06 and **29 exercises** for each of
Modules 07-09 (round 1 plus round 2). Modules 10-16 have round 1 only, **20 each**
(small, runnable `.py` files, one focus each).

Bonus track beyond the 11 foundations episodes. Same rules as the foundations
rounds: runnable alone with `python3 <file>`, visible output, no blocking
`input()` (simulate it as in Episode 07), stdlib only, one commit per file.
Each exercise uses only concepts from its module's lesson (and earlier
foundations episodes). If a small tool the lesson doesn't show is needed,
use it and explain it in a one-line `#` comment.

Commit message style: `Add Module NN exercise N` (module zero-padded).

## Module 01 - modules (ex01-ex26)

Lesson focus: import, from-import, as, standard library, `__name__`.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_import_math.py | import | Import math; print sqrt(144) and pi. |
| 02 | ex02_from_import.py | from import | `from math import ceil, floor`; print both for 4.3. |
| 03 | ex03_import_as.py | alias | `import random as rnd`; print rnd.randint(1, 6). |
| 04 | ex04_random_choice.py | random.choice | Pick a random day from a list of 7 days. |
| 05 | ex05_random_shuffle.py | random.shuffle | Shuffle a list of 5 numbers and print it. |
| 06 | ex06_math_tools.py | math functions | Show ceil, floor, and round of 7.6. |
| 07 | ex07_statistics_mean.py | statistics | Import mean and median; print both for a list. |
| 08 | ex08_math_constants.py | constants | Print math.pi and math.e. |
| 09 | ex09_random_sample.py | random.sample | Draw 3 unique lottery numbers from 1-49. |
| 10 | ex10_string_module.py | string constants | Print string.ascii_lowercase and string.digits. |
| 11 | ex11_name_guard.py | __name__ | Define greet(); run a demo under the __main__ guard. |
| 12 | ex12_power_and_gcd.py | math.pow/gcd | Print math.pow(2, 10) and math.gcd(24, 36). |
| 13 | ex13_random_seed.py | random.seed | Seed with 42, then print two randints (repeatable). |
| 14 | ex14_multiple_imports.py | several modules | Use math and random together in one small calc. |
| 15 | ex15_dice_roller.py | module + loop | Roll two dice 5 times with random; print each total. |
| 16 | ex16_mean_of_randoms.py | combine | Make 10 random numbers, print their mean. |
| 17 | ex17_math_floor_div.py | math vs // | Compare math.floor(7/2) with 7 // 2. |
| 18 | ex18_import_specific_pi.py | from import pi | `from math import pi`; area of a circle r=3. |
| 19 | ex19_choice_from_dict.py | random + dict | Pick a random key from a dict of capitals. |
| 20 | ex20_toolbox_summary.py | combine all | Use math, random and statistics in one summary script. |

### Round 2 (ex21-ex26)

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_hypotenuse.py | math.sqrt | Hypotenuse of a 3,4 right triangle (5.0). |
| 22 | ex22_random_letters.py | random + string | Build a 5-letter code with random.choice (varies). |
| 23 | ex23_coin_flips.py | random + loop | Flip a coin 10 times and count heads (varies). |
| 24 | ex24_number_summary.py | statistics | Print mean, median and range of a number list. |
| 25 | ex25_reduce_fraction.py | math.gcd | Reduce 24/36 to 2/3 using gcd. |
| 26 | ex26_own_module_demo.py | __name__ | Two functions with a __main__ guard demo. |

## Module 02 - sets (ex01-ex26)

Lesson focus: set creation, add/discard, union/intersection/difference, membership.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_make_set.py | create | Make a set with a duplicate; show it drops the duplicate. |
| 02 | ex02_empty_set.py | set() | Create an empty set with set(); add 3 items. |
| 03 | ex03_add_discard.py | add/discard | Add two items, discard one, print the set. |
| 04 | ex04_membership.py | in | Check two values against a set of banned words. |
| 05 | ex05_union.py | union | Union of two hobby sets with `|`. |
| 06 | ex06_intersection.py | intersection | Common friends of two people with `&`. |
| 07 | ex07_difference.py | difference | Items in set a but not b with `-`. |
| 08 | ex08_symmetric_difference.py | ^ | Items in exactly one of two sets with `^`. |
| 09 | ex09_dedupe_list.py | set(list) | Remove duplicates from a list, print sorted. |
| 10 | ex10_count_unique.py | len(set) | Count unique words in a sentence. |
| 11 | ex11_subset_check.py | <= | Check if one set is a subset of another. |
| 12 | ex12_set_from_string.py | set of chars | Unique letters in a word, sorted. |
| 13 | ex13_common_tags.py | intersection | Tags shared by 2 articles. |
| 14 | ex14_all_tags.py | union | All tags across 3 articles. |
| 15 | ex15_remove_stopwords.py | difference | Remove stopwords from a word set. |
| 16 | ex16_set_update.py | update | Use update() to add many items at once. |
| 17 | ex17_set_loop.py | loop | Loop over a set and print each item sorted. |
| 18 | ex18_unique_visitors.py | dedupe | Count unique visitor IDs from a list with repeats. |
| 19 | ex19_set_comparison.py | compare | Show two sets with same items are equal regardless of order. |
| 20 | ex20_set_summary.py | combine all | Two sets: print union, intersection, difference, sizes. |

### Round 2 (ex21-ex26)

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_superset_check.py | superset >= | Check a set contains all required items. |
| 22 | ex22_shared_letters.py | chars + intersection | Letters shared by two words, sorted. |
| 23 | ex23_only_in_each.py | difference | Items unique to each of two sets (both ways). |
| 24 | ex24_merge_unique.py | union | Merge two lists into one sorted, unique list. |
| 25 | ex25_disjoint_check.py | no overlap | Show two sets share nothing (empty intersection). |
| 26 | ex26_skills_three_sets.py | 3-set maths | Common and combined items across three sets. |

## Module 03 - comprehensions-and-generators (ex01-ex26)

Lesson focus: list/dict/set comprehensions, conditionals, nested, generators, yield.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_list_comprehension.py | list comp | Squares of 1-10 in one line. |
| 02 | ex02_filter_comprehension.py | if filter | Even numbers from 1-20 in a comprehension. |
| 03 | ex03_transform_strings.py | method in comp | Uppercase a list of names in a comprehension. |
| 04 | ex04_dict_comprehension.py | dict comp | Map numbers 1-5 to their squares. |
| 05 | ex05_set_comprehension.py | set comp | First letters of a list of names as a set. |
| 06 | ex06_conditional_expression.py | x if c else y | Label numbers even/odd in a comprehension. |
| 07 | ex07_nested_comprehension.py | nested | Build all (x, y) pairs for x,y in range(3). |
| 08 | ex08_flatten_list.py | flatten | Flatten a list of lists with a comprehension. |
| 09 | ex09_lengths_dict.py | dict comp | Map each word to its length. |
| 10 | ex10_generator_expression.py | gen expr | Sum squares 1-1000 with a generator expression. |
| 11 | ex11_yield_countdown.py | yield | Generator counting down from n to 1. |
| 12 | ex12_yield_evens.py | yield | Generator giving the first n even numbers. |
| 13 | ex13_comp_with_function.py | call in comp | Apply a function to each item in a comprehension. |
| 14 | ex14_filter_words.py | filter | Keep only words longer than 4 letters. |
| 15 | ex15_grid_coordinates.py | nested | 3x3 grid of "r,c" strings. |
| 16 | ex16_dict_from_two_lists.py | zip + dict comp | Pair names and scores into a dict (zip, commented). |
| 17 | ex17_generator_fibonacci.py | yield | Generator yielding the first n Fibonacci numbers. |
| 18 | ex18_comp_vs_loop.py | compare | Same result with a loop and a comprehension. |
| 19 | ex19_unique_lengths.py | set comp | Set of distinct word lengths. |
| 20 | ex20_comprehension_summary.py | combine all | Use a list, dict and generator comprehension in one script. |

### Round 2 (ex21-ex26)

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_cubes_list.py | list comp | Cubes of 1-5 in one line. |
| 22 | ex22_even_squares.py | filter + map | Squares of the even numbers 1-10. |
| 23 | ex23_price_with_tax.py | dict comp | Add 10% tax to each price in a dict. |
| 24 | ex24_longest_word.py | gen expr + max | Longest word length via a generator expression. |
| 25 | ex25_yield_squares.py | yield | Generator yielding the first n squares. |
| 26 | ex26_count_vowels.py | gen expr + sum | Count the vowels in a word. |

## Module 04 - string-formatting (ex01-ex26)

Lesson focus: f-strings, format specs, alignment, join/split, multiline.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_fstring_basics.py | f-string | Greet someone using an f-string. |
| 02 | ex02_two_decimals.py | .2f | Print a price to 2 decimal places. |
| 03 | ex03_thousands_separator.py | , | Print 1234567 with thousands separators. |
| 04 | ex04_percent_format.py | .0% | Print 0.875 as a percentage. |
| 05 | ex05_left_align.py | <width | Left-align 3 words in a width of 10. |
| 06 | ex06_right_align.py | >width | Right-align 3 numbers in a width of 8. |
| 07 | ex07_center_align.py | ^width | Center a title in a width of 20. |
| 08 | ex08_zero_padding.py | 0N | Print 7, 42, 100 each padded to 3 digits. |
| 09 | ex09_join_words.py | join | Join a list of words with ", ". |
| 10 | ex10_split_sentence.py | split | Split a sentence and print the word count. |
| 11 | ex11_table_rows.py | alignment | Print a 3-row aligned name/score table. |
| 12 | ex12_multiline_string.py | triple quotes | Print a 3-line address with one string. |
| 13 | ex13_currency_format.py | combine | Format a total as "Rs 1,234.50". |
| 14 | ex14_expression_in_fstring.py | f-string expr | Put a calculation directly inside an f-string. |
| 15 | ex15_padding_numbers_table.py | width + decimals | Table of items with right-aligned prices to 2dp. |
| 16 | ex16_repeat_and_join.py | join + repeat | Make a divider line and join rows under it. |
| 17 | ex17_split_csv_line.py | split(",") | Split "a,b,c" into fields and print each. |
| 18 | ex18_name_initials.py | format + join | Turn "ada lovelace" into "A.L." using split. |
| 19 | ex19_progress_bar.py | repeat + format | Print a text progress bar for 60% using "#" and "-". |
| 20 | ex20_receipt_formatting.py | combine all | Print an aligned receipt with prices and a total. |

### Round 2 (ex21-ex26)

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_bar_chart.py | repeat + alignment | Text bar chart with aligned names, "#" bars and numbers. |
| 22 | ex22_times_table_grid.py | nested loop + width | Print a 5x5 times table with right-aligned columns. |
| 23 | ex23_mask_card_number.py | slice + repeat | Show "1234567812345678" as 12 "*" then the last 4 digits. |
| 24 | ex24_title_box.py | center + repeat | Print a title centered inside a box of "*". |
| 25 | ex25_date_from_parts.py | zero padding + join | Turn 5, 3, 2024 into "05/03/2024". |
| 26 | ex26_marks_report.py | split + percent | Split "name,marks" lines into an aligned table with percentages. |

## Module 05 - dates-and-times (ex01-ex26)

Lesson focus: datetime, date, timedelta, strftime, strptime.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_today.py | date.today | Print today's date (output will vary). |
| 02 | ex02_date_parts.py | .year/.month/.day | Print the parts of today's date. |
| 03 | ex03_build_date.py | date(y,m,d) | Build a fixed date and print it. |
| 04 | ex04_weekday_name.py | strftime %A | Print the weekday name of a fixed date. |
| 05 | ex05_formatted_date.py | strftime | Format a date as dd/mm/yyyy. |
| 06 | ex06_days_between.py | subtraction | Days between two fixed dates. |
| 07 | ex07_add_days.py | timedelta | Add 30 days to a fixed date. |
| 08 | ex08_subtract_days.py | timedelta | Subtract 7 days from a fixed date. |
| 09 | ex09_month_name.py | strftime %B | Print the month name of a fixed date. |
| 10 | ex10_parse_date.py | strptime | Parse "2024-05-01" and print the year. |
| 11 | ex11_datetime_now.py | datetime | Build a datetime with hour and minute; print it. |
| 12 | ex12_age_in_days.py | subtraction | Days from a fixed birthday to a fixed date. |
| 13 | ex13_next_week.py | timedelta | Print the date 7 days after a fixed date. |
| 14 | ex14_is_weekend.py | weekday() | Check if a fixed date is a weekend. |
| 15 | ex15_countdown_days.py | subtraction | Days remaining to a fixed deadline from a fixed date. |
| 16 | ex16_format_long_date.py | strftime | Print "May 01, 2024" from a date. |
| 17 | ex17_parse_and_reformat.py | strptime+strftime | Parse one format and print another. |
| 18 | ex18_week_of_dates.py | timedelta loop | Print 7 consecutive dates from a start date. |
| 19 | ex19_days_in_year.py | subtraction | Days from Jan 1 to Dec 31 of one year. |
| 20 | ex20_event_summary.py | combine all | From a fixed event date print weekday, formatted date, days away. |

### Round 2 (ex21-ex26)

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_leap_year_check.py | timedelta | Use the day after Feb 28 to tell if 2023 and 2024 are leap years. |
| 22 | ex22_next_friday.py | weekday() + loop | Find the first Friday after a fixed date. |
| 23 | ex23_meeting_length.py | datetime subtraction | Minutes between a meeting's start and end time. |
| 24 | ex24_sort_date_strings.py | strptime + sort | Sort "dd/mm/yyyy" strings from oldest to newest. |
| 25 | ex25_overdue_books.py | compare dates | Print which books are past their due date on a fixed day. |
| 26 | ex26_count_weekdays.py | weekday() + loop | Count the Monday-Friday days in a fixed month. |

## Module 06 - advanced-oop (ex01-ex26)

Lesson focus: __str__, __repr__, __eq__, @property, class attributes, classmethod/staticmethod.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_str_method.py | __str__ | Class with __str__; print an instance. |
| 02 | ex02_repr_method.py | __repr__ | Class with __repr__; show it in a list. |
| 03 | ex03_eq_method.py | __eq__ | Two equal objects compare equal with ==. |
| 04 | ex04_property_area.py | @property | Circle.area as a property. |
| 05 | ex05_property_full_name.py | @property | Person.full_name from first and last. |
| 06 | ex06_class_attribute.py | class attr | Count instances with a shared class attribute. |
| 07 | ex07_classmethod_constructor.py | @classmethod | Alternative constructor with cls. |
| 08 | ex08_staticmethod.py | @staticmethod | Utility method that uses no self. |
| 09 | ex09_str_and_eq.py | combine dunders | Class with both __str__ and __eq__. |
| 10 | ex10_property_celsius.py | @property | Temperature.fahrenheit computed from celsius. |
| 11 | ex11_bank_property.py | @property | Account.balance_display formatted via property. |
| 12 | ex12_rectangle_area_perimeter.py | two properties | Rectangle with area and perimeter properties. |
| 13 | ex13_instance_counter_reset.py | class attr + classmethod | Count instances; classmethod resets the count. |
| 14 | ex14_vector_eq.py | __eq__ | Vector equality by components. |
| 15 | ex15_money_str.py | __str__ | Money class prints like "Rs 50.00". |
| 16 | ex16_classmethod_from_string.py | @classmethod | Build an object from "x,y" text. |
| 17 | ex17_staticmethod_validator.py | @staticmethod | Static method validates an email has "@". |
| 18 | ex18_property_read_only.py | @property | A property with no setter (computed each time). |
| 19 | ex19_playlist_length.py | @property | Playlist.total_minutes summed via property. |
| 20 | ex20_class_summary.py | combine all | Class using __str__, __eq__, a @property and a class attribute. |

### Round 2 (ex21-ex26)

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_product_total.py | @property | Product.total from price and quantity; change quantity and print it again. |
| 22 | ex22_repr_and_str.py | __repr__ + __str__ | One class with both; print the object, then a list of it. |
| 23 | ex23_find_in_list.py | __eq__ | Use "in" to find an equal object in a list. |
| 24 | ex24_shared_discount.py | class attr | Change a class attribute once and show every object's price change. |
| 25 | ex25_time_from_minutes.py | @classmethod + __str__ | Build a Time from 135 minutes and print "02:15". |
| 26 | ex26_shopping_cart.py | combine all | Cart of Item objects with a total property, __str__ and a static price check. |

## Module 07 - regular-expressions (ex01-ex29)

Lesson focus: re.search, re.findall, re.fullmatch, re.sub, re.split, groups.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_first_number.py | re.search | Find the first number in a sentence. |
| 02 | ex02_no_match.py | None check | Search for a number in text that has none; print a friendly message. |
| 03 | ex03_all_numbers.py | re.findall | List every number in a sentence. |
| 04 | ex04_sum_prices.py | findall + int | Find all prices in a text and add them up. |
| 05 | ex05_capital_words.py | [A-Z] | Find the words that start with a capital letter. |
| 06 | ex06_find_vowels.py | character set | Find every vowel in a word and count them. |
| 07 | ex07_starts_with.py | ^ | Check which lines start with "Error". |
| 08 | ex08_ends_with.py | $ + escaped dot | Print only the file names that end in ".py". |
| 09 | ex09_optional_letter.py | ? | Match both "color" and "colour". |
| 10 | ex10_whole_word.py | word edge | Find "cat" as a whole word, not inside "category". |
| 11 | ex11_check_pin.py | re.fullmatch | Check which of 3 texts are exactly 4 digits. |
| 12 | ex12_check_username.py | fullmatch + {} | Accept usernames of 3 to 8 letters, digits or underscores. |
| 13 | ex13_either_word.py | alternation | Find every "cat" or "dog" in a sentence. |
| 14 | ex14_page_range.py | groups | Get both numbers from "Pages 12-30" and print the page count. |
| 15 | ex15_named_groups.py | named groups | Get the day, month and year from "15-08-2024" by name. |
| 16 | ex16_hide_digits.py | re.sub | Replace every digit in a phone number with "*". |
| 17 | ex17_clean_spaces.py | re.sub | Turn repeated spaces into single spaces. |
| 18 | ex18_split_mixed.py | re.split | Split "red, green;blue" on commas and semicolons. |
| 19 | ex19_ignore_case.py | re.IGNORECASE | Count "python" in any mix of upper and lower case. |
| 20 | ex20_log_summary.py | combine all | From 4 log lines, extract the level and message and count the errors. |

### Round 2 (ex21-ex29)

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_find_emails.py | findall | Find every email address in a text. |
| 22 | ex22_date_tuples.py | findall + groups | Get each date in a text as a (day, month, year) tuple. |
| 23 | ex23_swap_names.py | sub + groups | Turn "Lovelace, Ada" into "Ada Lovelace". |
| 24 | ex24_find_hashtags.py | findall + group | List the hashtags in a post without the "#". |
| 25 | ex25_long_words.py | open-ended {} | Find the words with 6 or more letters. |
| 26 | ex26_keep_letters.py | negated set | Remove everything except letters and spaces. |
| 27 | ex27_check_time.py | fullmatch + alternation | Check which texts are real 24-hour times. |
| 28 | ex28_word_counts.py | findall + dict | Count each word, ignoring case and punctuation. |
| 29 | ex29_order_parser.py | combine all | Read order lines with named groups, total them and report bad lines. |

## Module 08 - csv-files (ex01-ex29)

Lesson focus: csv.reader, csv.writer, DictReader, DictWriter, headers, converting text to numbers.

Exercises that create a file must delete it at the end with `Path.unlink()`.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_read_rows.py | csv.reader | Read CSV text with io.StringIO and print each row. |
| 02 | ex02_skip_header.py | next | Print the header, then the data rows separately. |
| 03 | ex03_one_column.py | index | Print only the names column. |
| 04 | ex04_count_rows.py | loop | Count the data rows, without the header. |
| 05 | ex05_sum_column.py | int | Add up a marks column. |
| 06 | ex06_average_column.py | float | Average a price column to 2 decimal places. |
| 07 | ex07_dict_reader.py | DictReader | Print "name scored marks" using column names. |
| 08 | ex08_filter_rows.py | DictReader + if | Print the students who scored 80 or more. |
| 09 | ex09_highest_marks.py | DictReader + loop | Find the student with the highest marks. |
| 10 | ex10_write_rows.py | csv.writer | Write 3 rows to io.StringIO and print the text. |
| 11 | ex11_write_file.py | writer + with | Write a real CSV file, read it back, then delete it. |
| 12 | ex12_append_row.py | mode "a" | Add a row to an existing file, print it all, then delete the file. |
| 13 | ex13_dict_writer.py | DictWriter | Write 2 dictionaries with a header and print the text. |
| 14 | ex14_comma_in_value.py | quotes | Read a value containing a comma; compare with split(","). |
| 15 | ex15_semicolon_file.py | delimiter | Read data separated by semicolons. |
| 16 | ex16_rows_to_dict.py | csv + dict | Build a dictionary of name to marks. |
| 17 | ex17_group_totals.py | csv + dict | Total the spending for each category. |
| 18 | ex18_add_column.py | reader + writer | Add a "result" column of pass or fail and print the new CSV. |
| 19 | ex19_skip_bad_rows.py | try/except | Skip rows whose marks are not numbers and say which. |
| 20 | ex20_sales_report.py | combine all | Read sales, work out each row's total and print an aligned report. |

### Round 2 (ex21-ex29)

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_sort_rows.py | reader + sort | Print students from highest to lowest marks. |
| 22 | ex22_unique_cities.py | DictReader + set | List each city once, sorted. |
| 23 | ex23_count_by_group.py | csv + dict | Count how many books each author has. |
| 24 | ex24_pick_columns.py | reader + writer | Copy only the name and city columns to a new CSV. |
| 25 | ex25_missing_values.py | empty cells | Treat an empty marks cell as "not given" and average the rest. |
| 26 | ex26_tab_separated.py | delimiter | Turn comma-separated text into tab-separated text. |
| 27 | ex27_join_two_files.py | two CSVs + dict | Look up each student's city from a second CSV. |
| 28 | ex28_raise_prices.py | DictReader + DictWriter | Raise every price by 10% and print the new CSV. |
| 29 | ex29_class_report.py | combine all | Save marks to a file, read them back, print a report, delete the file. |

## Module 09 - decorators (ex01-ex29)

Lesson focus: functions as values, closures, @decorator, *args/**kwargs, functools.wraps, decorator arguments.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_function_in_variable.py | functions as values | Store a function in a variable and call it. |
| 02 | ex02_pass_function.py | function argument | Pass two different functions to one function that calls them. |
| 03 | ex03_functions_in_dict.py | dict of functions | Pick add or subtract from a dictionary and call it. |
| 04 | ex04_inner_function.py | nested function | Define and call a function inside another function. |
| 05 | ex05_make_greeter.py | closure | Return greeting functions for "Hello" and "Namaste". |
| 06 | ex06_make_counter.py | nonlocal | A counter function that goes up each time it is called. |
| 07 | ex07_wrap_by_hand.py | wrapping | Wrap a function without the @ sign. |
| 08 | ex08_first_decorator.py | @decorator | Print a line before and after a function using @. |
| 09 | ex09_any_arguments.py | *args/**kwargs | One decorator used on two functions with different arguments. |
| 10 | ex10_return_value.py | return | Decorate add(2, 3) and still get 5 back. |
| 11 | ex11_keep_name.py | functools.wraps | Compare __name__ with and without wraps. |
| 12 | ex12_shout.py | change result | A decorator that makes the returned text uppercase. |
| 13 | ex13_count_calls.py | nonlocal | Print how many times a function has been called. |
| 14 | ex14_time_function.py | time.perf_counter | Print how long a function took (output will vary). |
| 15 | ex15_positive_only.py | check arguments | Refuse negative numbers before calling the function. |
| 16 | ex16_repeat.py | decorator argument | Run a function 3 times with @repeat(3). |
| 17 | ex17_add_tag.py | decorator argument | Wrap returned text in a tag with @tag("b"). |
| 18 | ex18_two_decorators.py | stacking | Use two decorators on one function and show the order. |
| 19 | ex19_simple_cache.py | closure + dict | Save results so a repeated call skips the work. |
| 20 | ex20_login_required.py | combine all | Only run a function if the user is logged in; use wraps and any arguments. |

### Round 2 (ex21-ex29)

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 21 | ex21_make_power.py | closure | Build square and cube functions from one maker function. |
| 22 | ex22_apply_to_list.py | function argument | Apply any function to every item in a list. |
| 23 | ex23_show_arguments.py | *args/**kwargs | Print the arguments a function was called with. |
| 24 | ex24_round_result.py | decorator argument | Round a function's result with @round_to(2). |
| 25 | ex25_safe_divide.py | try/except | Print a friendly message instead of crashing on division by zero. |
| 26 | ex26_call_limit.py | argument + nonlocal | Allow a function to run only twice with @limit(2). |
| 27 | ex27_register_commands.py | dict + decorator | Collect functions in a dictionary with @command. |
| 28 | ex28_running_total.py | closure + nonlocal | A function that remembers the total spent so far. |
| 29 | ex29_decorator_summary.py | combine all | Stack a call logger and @repeat(2) on one function. |

## Module 10 - collections (ex01-ex20)

Lesson focus: Counter, most_common, defaultdict, deque, maxlen, namedtuple.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_count_votes.py | Counter | Count votes in a list; show that a missing item is 0. |
| 02 | ex02_count_letters.py | Counter + string | Count the letters in a word. |
| 03 | ex03_top_words.py | most_common | Print the 2 most common words in a sentence. |
| 04 | ex04_add_sales.py | Counter + | Add two days of sales together. |
| 05 | ex05_stock_left.py | Counter - | Subtract sold items from stock and print what is left. |
| 06 | ex06_update_counter.py | update | Count a first list, then add a second list to the same counter. |
| 07 | ex07_same_letters.py | compare Counters | Check if two words use exactly the same letters. |
| 08 | ex08_group_by_letter.py | defaultdict(list) | Group names by their first letter. |
| 09 | ex09_total_by_category.py | defaultdict(int) | Add up spending for each category. |
| 10 | ex10_unique_by_group.py | defaultdict(set) | Collect the unique cities for each country. |
| 11 | ex11_dict_vs_defaultdict.py | compare | Group words by length with a normal dict, then with defaultdict. |
| 12 | ex12_ticket_queue.py | append + popleft | Serve 3 people in the order they arrived. |
| 13 | ex13_front_and_back.py | appendleft + pop | Add and remove at both ends; print after each step. |
| 14 | ex14_recent_pages.py | maxlen | Keep only the last 3 pages visited. |
| 15 | ex15_take_turns.py | rotate | Rotate 3 players so each one goes first once. |
| 16 | ex16_undo_typing.py | deque as history | Type 3 words, then undo the last one. |
| 17 | ex17_point_tuple.py | namedtuple | Make a Point and print its parts by name. |
| 18 | ex18_book_records.py | list of namedtuples | Print the books with more than 300 pages. |
| 19 | ex19_changed_copy.py | _replace | Change the price in a copy; show the original is the same. |
| 20 | ex20_shop_summary.py | combine all | Use namedtuple sales, Counter and defaultdict to summarise a shop's day. |

## Module 11 - dataclasses (ex01-ex20)

Lesson focus: @dataclass, type hints, defaults, field, __post_init__, frozen, order, asdict, replace.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_first_dataclass.py | @dataclass | Make a Movie with a title and year and print it. |
| 02 | ex02_compare_objects.py | __eq__ for free | Show that two objects with equal fields are equal. |
| 03 | ex03_class_vs_dataclass.py | compare | Write the same class by hand and as a dataclass; print both. |
| 04 | ex04_default_values.py | defaults | Make drinks with and without giving a size. |
| 05 | ex05_change_a_field.py | attributes | Change one field and print the object again. |
| 06 | ex06_list_field.py | default_factory | Show that two carts do not share a list. |
| 07 | ex07_add_method.py | methods | Add a method that returns a friendly description. |
| 08 | ex08_total_property.py | @property | Product total from price and quantity. |
| 09 | ex09_list_of_objects.py | list + loop | Print the students who scored 80 or more. |
| 10 | ex10_check_values.py | __post_init__ | Refuse a negative price with ValueError and catch it. |
| 11 | ex11_computed_field.py | field(init=False) | Work out a rectangle's area when it is created. |
| 12 | ex12_clean_text.py | __post_init__ | Strip spaces and title-case a name on creation. |
| 13 | ex13_frozen_point.py | frozen | Try to change a frozen object and catch the error. |
| 14 | ex14_sort_scores.py | order | Sort scores from lowest to highest. |
| 15 | ex15_to_dictionary.py | asdict | Turn an object into a dictionary and print one value. |
| 16 | ex16_from_dictionary.py | ** unpacking | Build objects from a list of dictionaries. |
| 17 | ex17_changed_copy.py | replace | Copy a user with a new city; show the original is the same. |
| 18 | ex18_nested_objects.py | dataclass in dataclass | A Person with an Address; print the city. |
| 19 | ex19_save_as_json.py | asdict + json | Turn an object into JSON text and back into an object. |
| 20 | ex20_library_summary.py | combine all | A Library holding Book objects with an add method, a total property and a printed list. |

## Module 12 - sqlite-databases (ex01-ex20)

Lesson focus: connect, CREATE TABLE, INSERT with ?, SELECT, WHERE, ORDER BY, UPDATE, DELETE, GROUP BY, JOIN.

Use `":memory:"` so no file is left behind. An exercise that needs a real file
must close the connection and delete the file at the end with `Path.unlink()`.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_create_table.py | CREATE TABLE | Make a students table, add one row and print it. |
| 02 | ex02_insert_with_marks.py | ? values | Add 2 rows using ? and print them. |
| 03 | ex03_insert_many.py | executemany | Add 3 rows from a list at once. |
| 04 | ex04_loop_over_rows.py | SELECT + loop | Print "name scored marks" for every row. |
| 05 | ex05_filter_rows.py | WHERE | Print the students who scored more than 80. |
| 06 | ex06_sort_rows.py | ORDER BY | Print students from highest to lowest marks. |
| 07 | ex07_top_two.py | LIMIT | Print only the top 2 students. |
| 08 | ex08_find_one.py | fetchone | Look up one name that exists and one that does not. |
| 09 | ex09_search_names.py | LIKE | Find the names that start with "A". |
| 10 | ex10_count_and_average.py | COUNT + AVG | Print the number of students and their average. |
| 11 | ex11_update_row.py | UPDATE | Change one student's marks; print before and after. |
| 12 | ex12_delete_row.py | DELETE + rowcount | Delete one row and print how many were deleted. |
| 13 | ex13_automatic_ids.py | PRIMARY KEY | Add 3 tasks and show their automatic ids. |
| 14 | ex14_columns_by_name.py | sqlite3.Row | Read columns by name instead of by position. |
| 15 | ex15_no_duplicates.py | UNIQUE | Try to add the same email twice and catch the error. |
| 16 | ex16_undo_on_error.py | with connection | Show that an error undoes every change in the block. |
| 17 | ex17_group_totals.py | GROUP BY + SUM | Total the spending for each category. |
| 18 | ex18_join_tables.py | JOIN | Print each book with its author's name. |
| 19 | ex19_save_to_file.py | real file | Save a row, reopen the file to read it, then delete the file. |
| 20 | ex20_task_manager.py | combine all | Functions to add, finish and list tasks in one table. |

## Module 13 - iteration-tools (ex01-ex20)

Lesson focus: enumerate, zip, lambda, sorting with key, map, filter, any, all, reversed, itertools.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_numbered_list.py | enumerate | Print a shopping list numbered from 1. |
| 02 | ex02_find_positions.py | enumerate + if | Print every index where a value appears in a list. |
| 03 | ex03_pair_lists.py | zip | Print names next to their marks from two lists. |
| 04 | ex04_lists_to_dict.py | dict + zip | Build a dictionary from two lists. |
| 05 | ex05_uneven_lists.py | zip_longest | Pair two lists of different lengths; compare with zip. |
| 06 | ex06_small_lambda.py | lambda | Write the same function with def and with lambda. |
| 07 | ex07_sort_by_length.py | key=len | Sort words from shortest to longest. |
| 08 | ex08_sort_by_marks.py | key + reverse | Sort (name, marks) tuples from highest to lowest. |
| 09 | ex09_sort_two_rules.py | tuple key | Sort by marks high to low, then by name. |
| 10 | ex10_sort_dictionaries.py | key + dict | Sort a list of product dictionaries by price. |
| 11 | ex11_cheapest_and_dearest.py | min/max + key | Find the cheapest and the most expensive product. |
| 12 | ex12_map_prices.py | map | Add 10% to every price; show the comprehension too. |
| 13 | ex13_filter_words.py | filter | Keep only the words longer than 4 letters. |
| 14 | ex14_any_and_all.py | any + all | Check if any student failed and if all passed. |
| 15 | ex15_countdown.py | reversed | Print a countdown, then a word backwards. |
| 16 | ex16_join_lists.py | chain | Loop over three lists as if they were one. |
| 17 | ex17_all_outfits.py | product | Print every shirt and trouser combination. |
| 18 | ex18_match_pairs.py | combinations | List every match when 4 teams each play once. |
| 19 | ex19_running_balance.py | accumulate | Print the balance after each deposit and withdrawal. |
| 20 | ex20_race_results.py | combine all | Pair runners with times, sort them and print numbered places. |

## Module 14 - errors-and-context-managers (ex01-ex20)

Lesson focus: raise, else, finally, custom exceptions, raise from, __enter__/__exit__, contextmanager, suppress.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_raise_error.py | raise | Refuse a negative age with ValueError and catch it. |
| 02 | ex02_separate_errors.py | several except blocks | Give a different message for ValueError and ZeroDivisionError. |
| 03 | ex03_one_except.py | except with a tuple | Catch two error types with one except. |
| 04 | ex04_else_and_finally.py | else + finally | Show which parts run for a good and a bad value. |
| 05 | ex05_first_custom_error.py | class + Exception | Make a TooYoungError and catch it. |
| 06 | ex06_error_with_data.py | __init__ + super | A LowBalanceError that knows how much money is missing. |
| 07 | ex07_error_family.py | parent and child errors | Catch two different shop errors with their parent. |
| 08 | ex08_clearer_error.py | raise from | Turn a KeyError into a clearer error and print the cause. |
| 09 | ex09_raise_again.py | plain raise | Print a note, then pass the same error on. |
| 10 | ex10_collect_errors.py | list of errors | Check a form and report every problem at once. |
| 11 | ex11_first_with_block.py | __enter__ + __exit__ | Print a line when a with block starts and ends. |
| 12 | ex12_always_closes.py | __exit__ after an error | Show that the end runs even when the block fails. |
| 13 | ex13_with_timer.py | time.perf_counter | A Timer class that prints how long the block took (varies). |
| 14 | ex14_hide_an_error.py | return True | A with block that hides only ZeroDivisionError. |
| 15 | ex15_short_way.py | @contextmanager | Write a start and end message with yield. |
| 16 | ex16_yield_a_value.py | yield value | Hand a list to "with ... as" and print it at the end. |
| 17 | ex17_change_and_restore.py | finally | Change a setting inside the block and put it back after. |
| 18 | ex18_ignore_missing_file.py | suppress | Delete a file that may not exist, without a crash. |
| 19 | ex19_catch_printed_text.py | redirect_stdout | Store what a function prints in a variable. |
| 20 | ex20_safe_transfer.py | combine all | Move money between accounts with a custom error; undo it if it fails. |

## Module 15 - recursion-and-algorithms (ex01-ex20)

Lesson focus: recursion, base cases, linear search, binary search, bubble, selection and insertion sort.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_countdown.py | base case | Count down from 5 to 1, then print "Go!". |
| 02 | ex02_factorial.py | return value | Work out 5! with recursion; check it with a loop. |
| 03 | ex03_add_up_list.py | first + rest | Add up a list without a loop or sum(). |
| 04 | ex04_power.py | smaller step | Work out 2 to the power of 5 without **. |
| 05 | ex05_reverse_text.py | string slices | Reverse a word with recursion. |
| 06 | ex06_palindrome.py | two ends | Check if words read the same backwards. |
| 07 | ex07_count_digits.py | // 10 | Count the digits of a number without str(). |
| 08 | ex08_fibonacci.py | two calls | Print the first 10 Fibonacci numbers. |
| 09 | ex09_flatten_list.py | nested lists | Turn a list with lists inside into one flat list. |
| 10 | ex10_folder_tree.py | nested dictionary | Print a pretend folder tree with indents. |
| 11 | ex11_no_base_case.py | RecursionError | Show what happens without a base case and catch the error. |
| 12 | ex12_linear_search.py | check every item | Find a name in a list; return -1 if it is missing. |
| 13 | ex13_find_largest.py | loop + compare | Find the largest number without max(). |
| 14 | ex14_binary_search.py | halving | Find a number in a sorted list by cutting it in half. |
| 15 | ex15_count_steps.py | compare searches | Count the checks linear and binary search need for 1000 numbers. |
| 16 | ex16_bubble_sort.py | swap neighbours | Sort a list and print it after each round. |
| 17 | ex17_selection_sort.py | find the smallest | Sort by picking the smallest item left each time. |
| 18 | ex18_insertion_sort.py | slide into place | Sort by placing each item where it belongs. |
| 19 | ex19_pair_with_total.py | two ends of a sorted list | Find two numbers that add up to a target. |
| 20 | ex20_contact_book.py | combine all | Sort contacts with your own sort, then find one with binary search. |

## Module 16 - files-and-folders (ex01-ex20)

Lesson focus: pathlib, TemporaryDirectory, mkdir, iterdir, glob, rglob, stat, rename, shutil.

Do all file work inside a `TemporaryDirectory`, so no exercise leaves files behind.

| # | File | Focus | What to do (acceptance) |
|---:|---|---|---|
| 01 | ex01_path_parts.py | name, stem, suffix | Print the parts of a path. |
| 02 | ex02_practice_folder.py | TemporaryDirectory | Write a file in a temporary folder; show it is gone afterwards. |
| 03 | ex03_make_folder.py | mkdir + exist_ok | Make a folder twice without an error. |
| 04 | ex04_nested_folders.py | parents=True | Make a folder inside folders that don't exist yet. |
| 05 | ex05_list_folder.py | iterdir | Print the names of everything in a folder. |
| 06 | ex06_files_or_folders.py | is_file + is_dir | Say if each item is a file or a folder. |
| 07 | ex07_find_text_files.py | glob | Print only the .txt files. |
| 08 | ex08_search_everywhere.py | rglob | Find .txt files in a folder and the folders inside it. |
| 09 | ex09_file_sizes.py | stat | Print each file with its size in bytes. |
| 10 | ex10_biggest_file.py | max + key | Find the biggest file in a folder. |
| 11 | ex11_rename_file.py | rename | Rename a file and show the folder before and after. |
| 12 | ex12_change_ending.py | with_suffix | Rename every .txt file to .md. |
| 13 | ex13_copy_file.py | shutil.copy | Make a backup and show both files have the same text. |
| 14 | ex14_move_file.py | shutil.move | Move a file into another folder. |
| 15 | ex15_delete_files.py | unlink | Delete the .tmp files and keep the rest. |
| 16 | ex16_remove_folder.py | rmdir + rmtree | Show rmdir refuse a full folder, then use rmtree. |
| 17 | ex17_count_lines.py | glob + read_text | Count the lines in every .txt file. |
| 18 | ex18_number_photos.py | enumerate + rename | Rename photos to photo-01, photo-02 and so on. |
| 19 | ex19_sort_by_type.py | suffix + move | Move files into one folder per file type. |
| 20 | ex20_folder_report.py | combine all | Print the number of files and total size for each file type. |
