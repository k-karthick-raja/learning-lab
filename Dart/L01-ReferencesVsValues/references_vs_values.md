# Reference

var a = [1, 2];
var b = a;

- `a` is a label pointing to a list object (one box).
- `b = a` does not create a new box.
- It sticks a second label on the same box.
- List, Map and Set are references.
- They are also mutable — contents can change.

b.add(3);
print(a); // [1, 2, 3]

- Change through one label is seen through the other label.
- Same box, two labels.

***Assignment copies the label, not the box.***

# Value

var x = 5;
var y = x;
y = 10;
print(x); // 5

- Number, String and bool are values.
- `y = x` gives `y` its own copy.
- Changing `y` does not touch `x`.

# Rebinding vs Mutating

var m = [1, 2];
var n = m;
n = [9, 9];
print(m); // [1, 2]

- `n = [9, 9]` creates a new box and moves only the `n` label.
- `m` still points to the old box.
- Mutating (`n.add(3)`) changes the shared box.
- Rebinding (`n = [9, 9]`) moves only that label.

| Code | New Object Created? | Original Modified? |
|------|----------------------|---------------------|
| `b.add(3)` | ❌ No | ✅ Yes |
| `b = [...b, 3]` | ✅ Yes | ❌ No |
| `b = [9, 9]` | ✅ Yes | ❌ No |

# Spread — Copy Without Touching Original

List<int> addItem(List<int> list, int item) {
  return [...list, item];
}

- `...list` spreads the old items into a new list.
- Original list stays unchanged.
- Same for Map: `return {...scores, name: score};`

# Filtering Without Mutating

return all.where((t) => t.category == 'Groceries').toList();

- `where` picks matching items.
- `toList()` makes a new list.
- Original list is not changed.
- `remove` is different — it mutates the original and returns bool.

# BLoC Connection

- Mutating `state.list` and emitting the same state will not rebuild the UI.
- Same object = BLoC thinks nothing changed.
- Emit a new list: `[...state.list, item]`.
- New object = UI rebuilds.

# Garbage Collection

- Old object stays alive while any label points to it.
- Nothing points to it = Dart removes it (garbage collection).
- A forgotten reference keeps the object alive — that is how leaks happen.
