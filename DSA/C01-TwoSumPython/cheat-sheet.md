# Cheat Sheet — Class 1

**Signal:** pair + target + return positions → dictionary.

**Cheat steps:**
1. `remaining = target - value`
2. `remaining in seen` → return `[seen[remaining], i]`
3. Else `seen[value] = i`
4. Loop ends → `[-1, -1]`

**Complexity:** brute O(n²)/O(1) → better O(n) average time / O(n) space.

**Trap:** store before check = `[0,0]` self-pair. Python: `in`, not `.contain`. Indentation exact. Positions start at 0.

**One line:** Check first, store after — extra memory saves time.

**List vs dictionary search:** list `in` = one by one O(n); dictionary `in` = direct O(1) average.
