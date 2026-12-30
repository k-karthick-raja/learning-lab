# Dart Cheat Sheet — Lessons 7 + 8 + 9 + 10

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

## Stream (Lesson 10)
- Future = one result later, Stream = many results over time
- `async*` = stream function, `yield` = give one value, function continues
- `return` stops function, `yield` continues function
- `listen((n) => print(n))` = hear every value, next line runs first
- Stream error: `onError: (e) => ...` in listen
- Cancel must: `sub.cancel()` — illana memory leak
- `await for` = listen in order, waits for stream finish
- Flutter `StreamBuilder`: waiting, data, error
- BLoC state is a Stream — new state, UI rebuild

## One Line — Lesson 10
- Future = one later, Stream = many over time, listen = cancel marakkadha

## Phase 1 Exit Test — PASS (28 Dec 2026)
- Explain 3/3, predicts 10/10, write pass with one named gap
- Named constructor shape: `Sweet.free(this.name) : price = 0;`
- Use it direct: `var s = Sweet.free('laddu');` — no `=>`, no `s.free(...)`
- Gap to drill: named-constructor writing inside DSA warm-ups
- Next: Phase 2 DSA — arrays/hash maps, 6-step split

## DSA Day 1 — Arrays + Hash Map (29 Dec 2026)
- Method: split -> trace table -> skeleton -> code; no code before splitting
- 6 steps: say back input/output, split small, brute force in words, find pattern, code, test + complexity aloud
- Hash map = notebook: seen value -> index; `var seen = <int, int>{};`
- Two Sum: `need = target - nums[i]`; `seen.containsKey(need)` true na return `[seen[need]!, i]`, illana `seen[nums[i]] = i`
- Output indices, numbers illa
- Complexity: brute O(n^2), hash map one pass O(n) time, notebook O(n) space
- Duplicate check: Set dhaan, index thevai illa; `var s = <int>{};` `s.contains(x)` `true/false` small letter
- Syntax traps: `<int, int>` comma, `containsKey(...)` round bracket, `seen[need]!`, set literal `<int>{}` illana Map

- Repeated lookup signals: 1 already paathoma (duplicate/seen), 2 pair iruka (complement), 3 evlo vaati varudhu (frequency), 4 brute inner-loop search = notebook fast pannum
- Simple test: thedurom nu feel panna hash map

## One Line — DSA Day 1
- Repeated lookup = hash map notebook

## DSA Day 2 — Frequency + Anagram (29 Dec 2026)
- Frequency: value -> count notebook; `map[n] = (map[n] ?? 0) + 1;` first time null so 0+1
- One pass O(n) time, O(n) space
- Anagram: length check first, count both strings, compare loop key by key
- Map `==` trap: reference check dhaan, same content irundhaalum false; compare loop venum
- Spelling: `length` not `lenth`

## One Line — DSA Day 2
- Evlo vaati = frequency map, map compare loop dhaan

## DSA Day 3 — Two Pointers (30 Dec 2026)
- Signal: sorted list + pair, or rendu end compare
- Left start, right end, `while (left < right)` meet varaikum
- Sorted pair: sum > target na `right--`, sum < target na `left++`, equal na `[left, right]`
- Brute two loops O(n^2); two pointers O(n) time, O(1) space, notebook thevai illa
- Unsorted pair na hash map dhaan; sorted na two pointers space win
- Palindrome: `s[left] == s[right]` na rendu-me move, mismatch na false; reverse-compare brute O(n) space

## One Line — DSA Day 3
- Sorted pair = two pointers, rendu end meet
