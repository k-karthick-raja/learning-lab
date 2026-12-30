# Pattern ID Card — Two Pointers

| Signal | Cheat steps | Complexity brute -> better | Trap | One line |
|---|---|---|---|---|
| Sorted list + pair, or rendu end compare (palindrome) | 1. Left start, right end 2. Sum perusu `right--`, chinna `left++` 3. Equal na answer, meet varaikum | Brute O(n^2) time -> Two pointers O(n) time, O(1) space | List sorted illana work aagadhu, hash map dhaan; `else if` space | Sorted pair = two pointers, rendu end meet |

# Two Pointers — Rendu End Meet

- Signal: sorted list + pair problem, or rendu end compare
- Two fingers: `left` start-la, `right` end-la
- Rendu finger-um naduvula meet pannum varaikum move
- Notebook thevai illa, space O(1)

# Sorted Pair — Two Sum Sorted

- Input: sorted list + target. Output: pair index
- Brute force: two loops, every pair check, O(n²)
- Better: left + right sum check, one pass O(n)
- Sum target vida perusu: right kammi pannu (`right--`)
- Sum target vida chinna: left increase pannu (`left++`)
- Sum equal: answer `[left, right]`

```dart
List<int> twoSumSorted(List<int> nums, int target) {
  var left = 0;
  var right = nums.length - 1;
  while (left < right) {
    var total = nums[left] + nums[right];
    if (total > target) {
      right--;
    } else if (total < target) {
      left++;
    } else {
      return [left, right];
    }
  }
  return [-1, -1];
}
// [1, 2, 4, 6, 10], target 8 -> [1, 3]
```

- Why it works: sorted, so sum perusu na periya number dhaan problem
- Hash map also works, aana notebook space O(n); two pointers O(1)
- List sorted illana two pointers work aagadhu, hash map dhaan

# Palindrome — Rendu End Same Ah?

- Input: string. Output: true or false
- Brute force: reverse panni, original-oda compare, extra space O(n)
- Better: left + right letter compare, rendu-me move, space O(1)
- Oru pair mismatch na direct false

```dart
bool isPalindrome(String s) {
  var left = 0;
  var right = s.length - 1;
  while (left < right) {
    if (s[left] == s[right]) {
      left++;
      right--;
    } else {
      return false;
    }
  }
  return true;
}
// "madam" -> true
```

| Need | Use |
|---|---|
| Sorted list, pair thevai | Two pointers |
| Rendu end compare | Two pointers |
| Unsorted pair | Hash map notebook |
| Space kammi venum | Two pointers, O(1) |

***Sorted pair = two pointers, rendu end meet.***
