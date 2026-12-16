# Pattern Checklist — 4-month sprint

Progress metric is **patterns owned**, not problems solved. Reset 2026-12-04 to
match the 81-row queue in `tracker.csv`. **2026-12-15:** Arrays and Binary Search
fresh rows are `deferred` — served as the new question in Saturday revision
slots, not in the daily fresh queue. A pattern is `solid` only when **two
different problems** on it are solved cold in ≤ 35 min, correct complexity, no
hints. Re-solving a known problem does not count.

Status: `untouched` · `learning` · `shaky` · `solid`

| Topic | Pattern | Status | Canonical | Notes |
|---|---|---|---|---|
| Arrays | hash lookup | learning | Two Sum | c=4 revision 2026-12-13; needs a fresh variant |
| Arrays | prefix-suffix products | learning | Product of Array Except Self | c=2 2026-11-18 (idea peeked) → c=4 revision 2026-12-13; same problem, fresh variant still needed |
| Arrays | Kadane | learning | Maximum Subarray | c=3 2026-11-19; c=3 revision 2026-12-13; could not trace `-inf` vs `0` |
| Arrays | Boyer-Moore | **shaky** | Majority Element II | c=2 2026-12-14 (needed the optimal idea; 2 candidates + verify). Re-solve cold Sat 2026-12-19 |
| Arrays | index math | untouched | Next Permutation | |
| Arrays | matrix in-place | untouched | Set Matrix Zeroes / Spiral Matrix | |
| Arrays | prefix product | untouched | Maximum Product Subarray | |
| Hashing | hash set | learning | Longest Consecutive Sequence | c=2 → c=3 revision 2026-12-13; needs a fresh variant |
| Hashing | keyed grouping | untouched | Group Anagrams | |
| Hashing | prefix + count map | **shaky** | Subarray Sum Equals K | c=1 2026-12-16 (needed the optimal idea); re-solve Sat 2026-12-19 |
| Sorting | divide & conquer | learning | Merge Sort + Quick Sort | c=1 2026-12-16 (merge base-case bug, `len(arr)` vs `l>=r`); 1621 c=3 (sort+count) |
| Binary Search | bounds | untouched | Lower/Upper Bound, First/Last | |
| Binary Search | rotated array | untouched | Search in Rotated Sorted Array | |
| Binary Search | BS on answer | untouched | Koko / Ship Packages | |
| Binary Search | partition invariant | untouched | Median of Two Sorted Arrays | hard, last in block |
| Stacks | matching | learning | Valid Parentheses | c=1 → c=3; c=3 revision 2026-12-13; needs a **fresh** variant |
| Stacks | design (aux stack) | learning | Min Stack | c=2 2026-11-19 → c=4 revision 2026-12-13; same problem, `>=` desync trap known; fresh variant still needed |
| Stacks | monotonic stack | learning | NGE I / Daily Temps / Largest Rectangle | |
| Stacks | monotonic deque | untouched | Sliding Window Maximum | |
| Stacks | simulation | untouched | Asteroid Collision | |
| Strings | expand around center | untouched | Longest Palindromic Substring | |
| Strings | prefix scan | untouched | Longest Common Prefix | |
| Strings | parsing | untouched | String to Integer (atoi) | |
| Strings | symbol map | untouched | Roman to Integer | |
| Recursion | include / exclude | untouched | Subsets | |
| Recursion | backtracking | untouched | Combination Sum / Permutations | |
| Recursion | decision tree | untouched | Letter Combinations | |
| Linked List | reversal | learning | Reverse Linked List | |
| Linked List | fast / slow | untouched | Middle, Cycle II, Reorder | |
| Linked List | merge | untouched | Merge Two Sorted Lists | |
| Linked List | design (hash + DLL) | untouched | LRU Cache | |
| Bit | XOR | **shaky** | Single Number | micro-tasks 4/5 (d-alias missed) |
| Bit | bit counting | untouched | Single Number II / Counting Bits | |
| Bit | XOR + popcount | untouched | Minimum Bit Flips | |
| Sliding Window | variable window | untouched | Longest Substring No Repeat | |
| Sliding Window | window + count map | untouched | Char Replacement / Min Window | |
| Sliding Window | at most K | untouched | Subarrays with K Different Integers | |
| Two Pointers | two pointers | untouched | Container With Most Water | |
| Trees | iterative traversals | untouched | Pre/In/Postorder | |
| Trees | BFS levels | untouched | Level Order / Zigzag | |
| Trees | height / diameter | untouched | Diameter, Balanced | |
| Trees | post-order | untouched | Lowest Common Ancestor | |
| Trees | gain | untouched | Binary Tree Maximum Path Sum | hard |
| BST | inorder bounds | untouched | Validate BST | |
| BST | inorder order | untouched | Kth Smallest | |
| BST | BST search | untouched | LCA of a BST | |
| BST | iterator | untouched | BST Iterator | |
| Heaps | top-k | untouched | Kth Largest / Top K Frequent | |
| Heaps | k-way merge | untouched | Merge K Sorted Lists | |
| Heaps | two heaps | untouched | Median from Data Stream | |
| Graphs | grid BFS/DFS | untouched | Number of Islands / Flood Fill | |
| Graphs | multi-source BFS | untouched | Rotting Oranges | |
| Graphs | topological sort | untouched | Course Schedule II | |
| Graphs | bipartite / coloring | untouched | Is Graph Bipartite | |
| Graphs | union-find | untouched | Provinces / Connect Network | |
| Graphs | Dijkstra | untouched | Network Delay Time | |
| Graphs | BFS on implicit graph | untouched | Word Ladder | |
| Graphs | bridges (Tarjan) | untouched | Critical Connections | hard, stretch |
| Greedy | sort + two pointers | untouched | Assign Cookies / Lemonade | |
| Greedy | interval scheduling | untouched | Non-overlapping Intervals | |
| Greedy | reachability | untouched | Jump Game II | |

## Rules

- Max 1 canonical + 1 variant per pattern. Extras go to `reserve.md`.
- `shaky` patterns get one extra variant in the **revision** slot — not a whole
  re-teach, unless you score 1 twice on the same pattern.
- Update this table at the four checkpoints (Jan 3, Jan 31, Feb 28, Mar 21).
- A pattern is not `solid` because a row in the tracker says `done`. It is
  `solid` when the cold-condition test above is met.
