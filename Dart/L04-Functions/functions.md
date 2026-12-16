# Function
- A function is a reusable block of code.
- It takes input (parameters) and can give output (return value).
- `void` function returns nothing.
- Return type function returns a value. Caller must catch it, or the value is wasted.

```dart
int addHalwa(int count) {
  return count + 1;
}

void main() {
  print(addHalwa(5)); // 6
}
```

# Positional Parameter
- Value is given by order (sequence).
- Order wrong means meaning wrong.
- Same type values swapped gives no error. Silent bug.

```dart
void order(String sweet, String drink) {
  print('$sweet + $drink');
}

order('filter coffee', 'halwa'); // filter coffee + halwa (wrong meaning, no error)
```

# Optional Positional Parameter [ ]
- Parameter inside `[ ]` is optional.
- Give value or default value is used.
- Optional parameters come after required positional parameters.

```dart
void greet(String name, [String city = 'Chennai']) {
  print('Hi $name from $city');
}

greet('ram');            // Hi ram from Chennai
greet('ram', 'Madurai'); // Hi ram from Madurai
```

# Named Parameter { }
- Parameter inside `{ }` is named.
- Value is given by name, not by order.
- Order does not matter. Code is easy to read.
- Flutter widget parameters are named parameters.

```dart
void greet({required String name, String city = 'Chennai'}) {
  print('Hi $name from $city');
}

greet(name: 'ram'); // Hi ram from Chennai
```

# required, Default, Nullable
- Named parameter has only three choices.
- `required` — value must be given.
- Default value — if not given, default is assigned.
- Nullable `?` — if not given and no default, value is null.
- None of the three is a compile error.

```dart
void greet({String? name}) {
  print(name);
}

greet(); // null
```

```dart
void greet({String name}) {} // ERROR: no required, no default, not nullable
```

# Arrow Function =>
- Short form for a function with one expression.
- Return is automatic. No `return` keyword, no braces.

```dart
String shout(String word) => word.toUpperCase() + '!';
```

# Function Is a Value
- In Dart, a function is also a value.
- It can be stored in a variable.
- It can be passed to another function.
- Flutter `onPressed: () { }` is a function passed as a value (callback).

```dart
String tag(String s) => '#$s';

var t = tag;
print(t('halwa')); // #halwa
```

# Anonymous Function
- A function without a name.
- Mostly passed directly to another function.

```dart
var sweets = ['halwa', 'mysore pak', 'laddu'];
var long = sweets.where((s) => s.length > 5).toList();
print(long); // [mysore pak]
```

# Positional vs Named
| Positional | Named |
|---|---|
| ✅ Short to write | ✅ Easy to read |
| ❌ Order wrong = silent bug | ✅ Order does not matter |
| ❌ Meaning not clear in call | ✅ Name shows meaning in call |
| Good for 1-2 clear values | Good for many values, optional values |

***Positional = order, named = name, required = must, default = backup — function is also a value.***
