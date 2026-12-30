| Concept | One-Line Memory |
|---------|------------------|
| `late` | Set later, can change. Read before set = crash. |
| `late final` | Set later, only once. Second set = crash. |
| `??=` | Assign only if null. |
| Type promotion | After null check, local variable is treated as non-null. |
| Field promotion | Does not exist. Other code can change the field. |
| Local copy fix | `final o = owner;` then check `o`. |
| `List<String>?` | Box itself can be null. Items are always String. |
| `List<String?>` | Box always exists. Items can be null. |
| `?.` | Safe on null. Null receiver gives null, no crash. |
| `??` | Backup value. Does not assign. |
| `!` | A bet. Wrong bet = crash. |

# Most Important Lessons

If you remember only these statements, you'll understand most null safety:

- ?. safe, ?? backup, ! bet, late final once — local promotes, field doesn't.
- late delays the timing. final still means once.
- Promotion needs a guarantee. Fields give no guarantee.
- Null is still an item in a list. It counts in length.
