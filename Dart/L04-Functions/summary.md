# Summary

| Concept | One-Line Memory |
|---|---|
| Positional parameter | Value by order. Order wrong, meaning wrong, no error. |
| Optional positional `[ ]` | Give value or default is used. |
| Named parameter `{ }` | Value by name. Order does not matter. |
| `required` | Value must be given. |
| Default value | Not given means default is assigned. |
| Nullable named `?` | Not given and no default means null. |
| Arrow function `=>` | One expression, return is automatic. |
| `void` | Returns nothing. |
| Return value | Caller must catch it, or it is wasted. |
| Function is a value | Store it, pass it. `onPressed` is this. |
| Anonymous function | Function without a name, passed directly. |

# Most Important Lessons
- Symbols carry the meaning. Read `{ }`, `[ ]`, `?` before words.
- Named parameter without required, default, or nullable is a compile error.
- Named call syntax works only for named parameters. Positional function with named call is an error.
- Flutter widgets use named parameters. Some are `required` (like `Text` data), many are optional; `onPressed` is a function value.
