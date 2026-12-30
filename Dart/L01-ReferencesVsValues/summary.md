| Concept | One-Line Memory |
|---------|------------------|
| Reference | A label pointing to one box. List, Map, Set. |
| Value | Own copy. Number, String, bool. |
| `b = a` (list) | Second label on the same box. No new box. |
| Mutating | `b.add(3)` changes the shared box. Both labels see it. |
| Rebinding | `b = [9, 9]` moves only the `b` label. |
| Spread `[...list, item]` | New list (shallow copy). Original unchanged, nested objects still shared. |
| Map spread `{...map, k: v}` | New map. Original unchanged. |
| `where(...).toList()` | Filter into a new list. Original unchanged. |
| BLoC emit | Emit a new object/list. Same reference = no change seen, no rebuild. |
| Garbage collection | No label points to it = Dart removes it. |

# Most Important Lessons

If you remember only these statements, you'll understand most Dart behaviour:

- Lists share one box; numbers get their own copy.
- Assignment copies the label, not the box.
- Mutating changes the box. Rebinding moves the label.
- Spread makes a new box without touching the old one.
- BLoC needs a new object to see the change.
