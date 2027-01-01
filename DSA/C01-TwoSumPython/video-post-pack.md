# HalwaTech Episode 14 — Video Post Pack (approval needed before posting)

**Title:** Self-Pair Trap?! | DSA in 60 Seconds | HalwaTech

**Hook (my mistake):** "Naan store panni apram check pannen. Answer [0,0] vandhuduchu. Oru number thannoda dhaan pair aayiduchu!"

**Script (concept shortcut, no line-by-line coding):**
- Signal: pair + target, positions return pannanum.
- Cheat: remaining = target - value. Dictionary-la iruka check pannu. Irundha rendu position-um return. Illana value:position store pannu.
- Complexity: nested loop O(n²). Dictionary one loop O(n), extra memory O(n).
- Trap: store first panna number thannoda pair aagum. Python-la `.contain` illa, `in` dhaan.
- One line: Check first, store after.

**Pause-and-answer:** `[4, 6, 9]`, target 8. Store-first version enna return pannum? (Pause) [0,0] — wrong. Correct version [-1,-1].

**Interviewer follow-up:** "Why extra memory?" — "I use extra memory to save time: O(n²) to O(n)."

**Pinned comment:** `[5, 2, 8]` target 10. Store-first code enna return pannum? Comment-la sollunga 👇

**Caption:** Two Sum shortcut: check first, store after. #DSA #Python #CodingInterview #HalwaTech

Status: script pack only. Video build + post only after KKR approval.
