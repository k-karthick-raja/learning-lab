| Concept | One-Line Memory |
|---------|------------------|
| `var` | Type locked from the first value. Label moves only to same type. |
| `dynamic` | No type lock, no safety net. Runtime errors. |
| `final` | Label locked after one set. A mutable box inside can still change. |
| `const` | Label and box locked. Value fixed at compile time, same value reused. |
| `String?` | The box can be empty (null). |
| `??` | Backup value when null. |
| `?.` | Safe access. Null in, null out, no crash. |
| `!` | A promise "not null". Wrong promise = crash. |
| Stack | Where labels live. Gone when the function ends. |
| Heap | Where objects live. Survives while a label points to it. |

# Most Important Lessons

If you remember only these statements, you'll understand most Dart behaviour:

- var locks the type, final locks the label, const locks everything, ? lets the box be empty.
- final list can grow, but the label cannot move.
- dynamic removes the safety net — use it rarely.
- Labels die with the function. Objects live on the heap.
