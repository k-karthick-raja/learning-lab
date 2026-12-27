# Dart Cheat Sheet — Lessons 7 + 8 + 9

## Class and Object
- class = mould, object = piece
- `Sweet('halwa', 100)` creates one piece
- Two objects, same values: `a == b` is false (different pieces)
- `const` objects: same piece reused, `a == b` is true
- `print(object)` gives `Instance of 'Sweet'`

## Constructors
- Normal: `Sweet(this.name, this.price);`
- Named: `Sweet.free() : name = 'sample', price = 0;`
- Named constructor = different way to create, name tells purpose
- `final` field: set once, cannot change

## Getter, Static, Private
- Getter: `int get total => price * qty;` — use without brackets: `s.total`
- Method: needs brackets: `s.taste()`
- `static` = one shared board for all objects
- `_balance` = private, same file only
- copyWith = new object, old object unchanged

## Inheritance — extends
- Child gets parent code free
- One parent only
- `@override` = child changes parent method
- `super.taste()` = call parent method
- `child is Parent` = true

## Abstract Class
- Idea only, no object: `Sweet()` is error
- Empty method: child must write it
- Ready method: child gets it free
- Example: abstract `Payment`, child `UpiPayment`

## Interface — implements
- Full promise, nothing free
- Child writes every method
- Many interfaces allowed: `implements A, B`
- Missing method = compile error

## Mixin — with
- Extra power added to a class
- Many mixins allowed: `with Discount, FreeDelivery`
- Flutter: `with TickerProviderStateMixin` = animation power

## One Lines
- class = mould, object = piece, const = one piece reused, == = same piece check
- extends = free parent, abstract = idea only, implements = full promise, with = extra power

## Async — Future (Lesson 9)
- Future = token, result coming later (API, file, database)
- `Future<int>` = int when ready, `Future<void>` = only work finishes
- Dart does not wait by default, next line runs first
- `await` = wait here, then continue; needs `async`; UI does not freeze
- `async` function always returns a Future
- Queue trap: zero delay also queues — `1, 3, 2` order
- Error: `try { await ... } catch (e) { fallback }`
- No-await way: `.then(...)` success, `.catchError(...)` error
- `Future.wait` = many calls together, faster than one by one
- Flutter `FutureBuilder`: waiting (spinner), data, error

## One Line — Lesson 9
- Future = result later, await = wait here, queue = current code first
