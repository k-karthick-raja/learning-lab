# While Loop

- Runs while the condition is true
- The condition must change inside the loop
- If the condition never changes, infinite loop

```dart
var count = 0;
while (count < 3) {
  print(count);
  count++;
}
```

# For Loop

- Init, condition, increment in one line
- Use when the count is known
- `<` vs `<=` is the off-by-one trap

```dart
for (var i = 1; i <= 3; i++) {
  print(i);
}
```

# For-In Loop

- Iterates a List or Set, no index needed
- String has no for-in, use an index loop

```dart
for (var s in sweets) {
  print(s);
}
```

# Break and Continue

- `break` stops the loop
- `continue` skips the current round

# Switch

- Dart switch needs no `break`
- No fall-through
- `default:` not `case default:`

```dart
switch (day) {
  case 'sat':
    print('rest');
  default:
    print('office');
}
```

# Modulo

- `%` gives the remainder
- `9 % 3` is 0, so 9 is a multiple of 3
- `n % 10` gives the last digit
- `n ~/ 10` removes the last digit

# Strings

- `trim()` removes spaces at both ends only
- `split(' ')` gives a List of words
- `contains('lw')` checks a part exists
- `replaceAll('a', 'A')` replaces every match
- `substring(1, 3)` end index is exclusive

# Nested Loop

- Outer loop one round, inner loop runs fully
- Trace on paper with a table: i, j, row

***for = count theriyum, while = condition varaikum, % = meedhi — condition maarala na infinite.***
