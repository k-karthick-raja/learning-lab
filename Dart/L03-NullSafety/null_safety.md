# late

late String sweet;
print(sweet); // crash — LateInitializationError

late String sweet;
sweet = 'halwa';
sweet = 'mysore pak';
print(sweet); // mysore pak

- `late` is a promise: "I will fill it later."
- Read before filling = crash.
- Without `final`, the value can change many times.

# late final

late final String sweet;
sweet = 'halwa';
sweet = 'mysore pak'; // crash — already initialized

- Set later, but only once.
- `late` delays the timing. `final` still means once.
- Second set = LateInitializationError.
- It does not matter if the set happens inside a function. Assignment is assignment.

***late = later varum, final = oru vaati dhaan.***

# Flutter Use — late final

class _MyScreenState extends State<MyScreen> {
  late final TextEditingController _controller;

  @override
  void initState() {
    super.initState();
    _controller = TextEditingController();
  }
}

- Created once in `initState`.
- Never reassigned after that.
- This is why `late final` exists.

# ??= Assign If Null

String? sweet;
sweet ??= 'halwa';
sweet ??= 'mysore pak';
print(sweet); // halwa

- `??=` assigns only if the variable is null.
- Already has a value = does nothing.
- Long form: `if (sweet == null) sweet = 'halwa';`
- `??` alone is only a backup. It does not assign.

# Type Promotion

String? name = 'ram';
if (name != null) {
  print(name.length); // ok
}

- After the null check, Dart treats `name` as String inside the block.
- This is type promotion.
- Works for local variables and parameters.
- Nobody else can change a local variable between check and use.

class Shop {
  String? owner;
  void show() {
    if (owner != null) {
      print(owner.length); // ERROR
    }
  }
}

- `owner` is a class field. Promotion does not work on fields.
- Another method can set `owner = null` between check and use.
- Dart cannot guarantee, so Dart refuses.
- Local variable = phone in your pocket. Field = TV in the hall, anyone can switch it off.

Fix — local copy:

void show() {
  final o = owner;
  if (o != null) {
    print(o.length); // ok, o is local
  }
}

Or safe access: `print(owner?.length);`

***Local promotes, field doesn't.***

# Nullable Collections

List<String>? box1;
List<String?> box2 = ['halwa', null];

- `List<String>?` — the box itself can be null. If the box exists, every item is a String.
- `List<String?>` — the box always exists. Items inside can be null.
- `['halwa', null]` into `List<String>?` = error. Into `List<String?>` = ok.
- Null is still an item. It occupies a slot. `['halwa', null, null].length` is 3.

# Which Tool When

| Tool | Meaning | Null Behaviour |
|------|---------|-----------------|
| `?.` | Safe access | Null in, null out. No crash, no error. |
| `??` | Backup value | Null = use the backup. Does not assign. |
| `??=` | Assign if null | Fills only when empty. |
| `!` | Bet / promise | Wrong bet = crash. Only when 100% sure. |
| `late` | Promise to fill later | Read before filling = crash. |

Text(user.name ?? 'Guest') // name illana Guest, crash illa
snapshot.data!.length // data null na crash
snapshot.data?.length ?? 0 // safe version
