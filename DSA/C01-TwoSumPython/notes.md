# Class 1 — List, Dictionary, Two Sum (Python)

| Signal | Cheat steps | Complexity | Trap | One line |
|---|---|---|---|---|
| Pair + target, return positions | remaining = target - value → check dictionary → store value:position | Brute O(n²) time, O(1) space → Better O(n) average time, O(n) space | Store first = number pairs with itself | Check first, store after |

## List
- Items in order, found by position, positions start at 0.
- `fruits[1]` gives the second item.
- `enumerate` gives position and value together.
- `"banana" in fruits` checks one by one: O(n).

## Dictionary
- Key → value. Store `value: position` for Two Sum.
- `"apple" in price` is direct lookup: O(1) on average.
- Python uses `in`, not `.contain`.

## Two Sum
Brute force: nested loops, inner loop starts at `i + 1` so an item never pairs with itself. About 5 crore pairs for 10,000 numbers in the worst case: O(n²).

Better: one loop with a dictionary.

```python
def two_sum(nums, target):
    seen = {}  # value -> position
    for i, value in enumerate(nums):
        remaining = target - value
        if remaining in seen:
            return [seen[remaining], i]
        seen[value] = i
    return [-1, -1]
```

Verified: `[8,3,12,6], 15 → [1,2]`; `[7,7], 14 → [0,1]`; `[3,9,5], 6 → [-1,-1]`.

## My mistakes in class
- Wrote `.contain` — Python uses `in`.
- Indentation off by one on two lines. Python is strict.
- Trace said dictionary `{7: 1}` — correct is `{7: 0}`, positions start at 0.
- Logic was right; I went straight to the dictionary solution.

## Why check first, store after
Store first, then check: `[3,9,5]`, target 6 stores `{3:0}`, finds itself, returns `[0,0]` — same item twice, wrong. Check first means the current number can never pair with itself. It is about correctness, not memory.

## Interview script
"Brute force is two loops, O(n²) time. I can improve it with a dictionary of value to position. For each number I check if target minus that number is already there. If yes, I return both positions; if not, I store it. That is O(n) time on average and O(n) space. I use extra memory to save time."

## Homework
- Before Monday, 10 minutes: type `two_sum` from memory, run `[3,9,5]` target 6 and `[7,7]` target 14. Expect `[-1,-1]` and `[0,1]`.
- Class also set practice-company shortlist and a resume-history task due 2 Jan — tracked in the career plan, details kept out of these notes.
