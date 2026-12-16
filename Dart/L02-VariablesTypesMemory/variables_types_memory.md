# var

var x = 5;
x = 'hello'; // error

- `var` takes the type from the first value.
- Here `x` becomes `int`. The type is locked.
- The label can move only to the same type.
- String into an int variable = compile error.

***var locks the type.***

# dynamic

dynamic x = 5;
x = 'hello';
print(x); // hello

- `dynamic` has no type lock.
- Any type can go in, any time.
- No safety net — mistakes break at runtime, not compile time.
- Use only when the type is genuinely unknown, like JSON data.

# final

final a = [1, 2];
a.add(3);
print(a); // [1, 2, 3]
a = [9, 9]; // error

- `final` locks the label, not the box.
- Contents of the box can still change.
- The label cannot move to a new box.
- For a String, reassignment is the only change — so `final name` can never change.

***final locks the label.***

# const

const a = [1, 2];
a.add(3); // error

- `const` locks the label and the box.
- The value is frozen at compile time.
- Nothing can change, ever.

***const locks everything.***

| Keyword | Label Can Move? | Box Contents Can Change? | Type Can Change? |
|---------|------------------|---------------------------|-------------------|
| `var` | ✅ Yes (same type) | ✅ Yes | ❌ No |
| `dynamic` | ✅ Yes | ✅ Yes | ✅ Yes |
| `final` | ❌ No | ✅ Yes | ❌ No |
| `const` | ❌ No | ❌ No | ❌ No |

# Null Safety — Intro

String name = 'ram';
name = null; // error

String? name = 'ram';
name = null; // ok

- `String` will never accept null.
- `String?` means the box can be empty.
- `?` lets the box be empty.

String? name;
print(name ?? 'guest'); // guest
print(name?.length); // null, no crash
print(name!.length); // crash

- `??` backup value when null.
- `?.` safe access — null in, null out.
- `!` is a promise "not null" — wrong promise = crash.

# Memory — Stack and Heap

List<int> makeList() {
  var list = [1, 2];
  return list;
}

- Labels (variables) live on the stack.
- Objects (lists, maps) live on the heap.
- Function ends = its labels disappear.
- The object survives while some label points to it.
- Nothing points to it = garbage collector removes it.
