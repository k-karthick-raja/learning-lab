# Pattern ID Card — Hash Map Notebook

| Signal | Cheat steps | Complexity brute -> better | Trap | One line |
|---|---|---|---|---|
| Repeated lookup: already paathoma? pair iruka? evlo vaati? | 1. Need = target - current 2. Notebook-la need iruka check 3. Illana save value -> index, next | Brute O(n^2) time -> Hash map O(n) time, O(n) space | Output indices, numbers illa; `containsKey(need)` round brackets; `seen[need]!` | Repeated lookup = hash map notebook |

# DSA Method — Split First, Code Later

- Step 1: Read and say it back — input, output, limits
- Step 2: Split it small — what to find, what to remember
- Step 3: Brute force first, in words
- Step 4: Find the pattern
- Step 5: Code from the split, no code before splitting
- Step 6: Test by hand, edge cases, say complexity aloud
- Method that works: split -> trace table -> skeleton -> code

# Hash Map — Notebook Memory

- Hash map is a notebook: seen value with its index
- Repeated lookup problem = hash map pattern
- Lookup in map is fast, no full list search again
- Syntax traps: `<int, int>` comma, `containsKey(need)` round brackets, `seen[need]!` for nullable value

```dart
var seen = <int, int>{};    // value -> index
seen[2] = 0;                // save in notebook
print(seen[2]);             // 0
print(seen.containsKey(7)); // false
```

# Two Sum — Complement Pattern

- Target 9, current 2, need is 7
- Need = target - current, this is complement
- Check notebook: need already seen?
- Seen: answer is notebook index and current index
- Not seen: save current value and index, move next
- Output is indices, not numbers

```dart
List<int> twoSum(List<int> nums, int target) {
  var seen = <int, int>{};
  for (var i = 0; i < nums.length; i++) {
    var need = target - nums[i];
    if (seen.containsKey(need)) {
      return [seen[need]!, i];
    }
    seen[nums[i]] = i;
  }
  return [];
}
// [2, 7, 11, 15], target 9 -> [0, 1]
```

# Complexity — Say It Aloud

- Brute force: every number checks full list, time O(n^2)
- Hash map: list one pass only, time O(n)
- Notebook saves up to n values, space O(n)
- 100 numbers, hash map way is about 100 steps

# Contains Duplicate — Set Pattern

- Only need to know: seen before or not
- Index not needed, so Set is enough, Map is extra
- Seen again = duplicate true, return early
- Syntax traps: `<int>{}` for set literal, `contains` not `has`, `true`/`false` small letters, variable case must match

```dart
bool hasDuplicate(List<int> nums) {
  var numSet = <int>{};
  for (var i = 0; i < nums.length; i++) {
    if (numSet.contains(nums[i])) {
      return true;
    }
    numSet.add(nums[i]);
  }
  return false;
}
// [4, 1, 2, 1, 2] -> true
```

# Pattern Choice

| Need | Use |
|---|---|
| Value with index / count | Map |
| Seen or not only | Set |
| Repeated lookup | Hash map notebook |

***Repeated lookup = hash map notebook.***

# Repeated Lookup Signals — Hash Map Eppo?

- Signal 1: Already paathoma? Duplicate / seen check
- Signal 2: Pair iruka? Two Sum complement check
- Signal 3: Evlo vaati varudhu? Frequency count
- Signal 4: Brute force inner-loop search — notebook fast pannum
- Simple test: thedurom nu feel panna, hash map
