# Summary

| Concept | One-Line Memory |
|---|---|
| List `[ ]` | Ordered values, duplicates allowed, index from 0. |
| Set `{ }` | Unique values only. Duplicate is silently ignored, no error. |
| Map `{ key: value }` | Key-value pairs. Keys unique. Mostly JSON. |
| Missing map key | Gives null, no crash. Use `??` backup. |
| Wrong list index | RangeError crash. |
| Map assignment | Key exists = update, key missing = add. |
| `remove` vs `removeAt` | `remove` by value, `removeAt` by index. |
| Spread `...` | Copies into a new collection. Original unchanged. |
| Collection-if | `if` inside children list shows or hides a widget. |
| Case sensitivity | `'halwa'` and `'Halwa'` are different values. |

# Most Important Lessons
- Symbols carry the meaning. `[ ]` List, `{ }` Set or Map, `key: value` means Map.
- Set duplicate and map update are silent behaviour, not errors.
- Map key miss is safe (null). List index miss is a crash (RangeError).
- Flutter children is a List. JSON is a Map.
