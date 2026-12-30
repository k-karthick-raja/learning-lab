# Pattern ID Card — Frequency Map

| Signal | Cheat steps | Complexity brute -> better | Trap | One line |
|---|---|---|---|---|
| Evlo vaati varudhu? Same letters, different order? | 1. Length check first (anagram) 2. Count map: `(map[key] ?? 0) + 1` 3. Compare loop, key by key | Brute O(n^2) / sort O(n log n) -> Frequency map O(n) time, O(n) space | Map `==` false dhaan, compare loop dhaan; `length` spelling; `?? 0` marakkadha | Evlo vaati = frequency map, map compare loop dhaan |

# Frequency Count — Evlo Vaati Varudhu?

- Signal: "evlo vaati varudhu?" — count problem, frequency map
- Notebook saves value -> count, not index
- Trace first: current value, count before, count after
- One pass, time O(n), space O(n)

```dart
Map<int, int> frequency(List<int> nums) {
  var numsMap = <int, int>{};
  for (int i = 0; i < nums.length; i++) {
    numsMap[nums[i]] = (numsMap[nums[i]] ?? 0) + 1;
  }
  return numsMap;
}
// [1, 2, 2, 3, 2] -> {1: 1, 2: 3, 3: 1}
```

- Key line: `(map[key] ?? 0) + 1` — first time null, so 0 + 1
- `??` backup from Lesson 3, same trap, new shape

# Anagram — Same Letters, Different Order

- Input: two strings. Output: true or false
- First check: length same? Illana direct false
- Count letters of both strings in maps
- Compare counts letter by letter

```dart
bool isAnagram(String a, String b) {
  if (a.length != b.length) return false;
  var aMap = <String, int>{};
  var bMap = <String, int>{};
  for (int i = 0; i < a.length; i++) {
    aMap[a[i]] = (aMap[a[i]] ?? 0) + 1;
  }
  for (int j = 0; j < b.length; j++) {
    bMap[b[j]] = (bMap[b[j]] ?? 0) + 1;
  }
  for (var key in aMap.keys) {
    if (aMap[key] != bMap[key]) return false;
  }
  return true;
}
// "listen", "silent" -> true
```

# Map == Trap — Reference Check

- `aMap == bMap` is false, even same content
- Map is like list: `==` checks same box, not same content
- Compare panna loop dhaan: every key, count same?
- Spelling trap: `length`, not `lenth`

| Need | Use |
|---|---|
| Count of each value | Frequency map |
| Same letters check | Count both, compare loop |
| Map equality | Loop, never `==` |

***Evlo vaati = frequency map, map compare loop dhaan.***
