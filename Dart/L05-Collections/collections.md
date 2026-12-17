# Collections
- A collection holds many values in one variable.
- Three main collections: List, Set, Map.
- Symbols carry the meaning: `[ ]` is List, `{ }` is Set or Map.

# List [ ]
- Ordered values. Index starts from 0.
- Duplicate values are allowed.
- Wrong index crashes with RangeError.

```dart
var cart = ['halwa', 'laddu'];
cart.add('mysore pak');
cart.remove('laddu');   // remove by value
cart.removeAt(0);       // remove by index
print(cart.length);
print(cart.first);
```

# Set { }
- Only unique values. No duplicates.
- Duplicate add is silently ignored. No error.
- Duplicate in literal is silently removed. No error.
- Values are case-sensitive. `'halwa'` and `'Halwa'` are different values.

```dart
var sweets = {'halwa', 'laddu'};
sweets.add('halwa');
print(sweets.length); // 2
```

# Map { key: value }
- Key-value pairs. Keys are unique.
- Mostly used for JSON data.
- Missing key gives null. No crash. Use `??` for backup value.
- Assignment does two jobs: key exists means update, key missing means add. No error.

```dart
var prices = {'halwa': 100, 'laddu': 80};
print(prices['halwa']);            // 100
print(prices['mysore pak'] ?? 0);  // 0
prices['halwa'] = 120;             // update
prices['mysore pak'] = 90;         // add
```

# Spread ...
- Spread copies items into a new collection.
- Original collection does not change.

```dart
var base = ['halwa', 'laddu'];
var full = [...base, 'mysore pak'];
print(base.length); // 2
print(full.length); // 3
```

# Collection-if
- `if` inside a collection literal.
- Condition true means item is added, false means item is skipped.
- Flutter `Column` / `Row` children use this to show or hide widgets.

```dart
Column(
  children: [
    Text('Hi'),
    if (isLoggedIn) Text('Profile'),
  ],
)
```

# List vs Set vs Map
| List | Set | Map |
|---|---|---|
| ✅ Ordered, index access | ✅ Unique values only | ✅ Key-value lookup |
| ✅ Duplicates allowed | ❌ Duplicates silently removed | ✅ Keys unique, values can repeat |
| ❌ Wrong index = RangeError crash | No index | ✅ Missing key = null, safe |
| Cart, widget children | Tags, selected ids | JSON, prices, settings |

***List = order + duplicates, Set = unique, Map = key-value — key miss null, index miss crash.***
