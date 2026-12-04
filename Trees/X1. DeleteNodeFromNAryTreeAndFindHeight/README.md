# Delete Nodes from an N-ary Tree and Find Its Height

## Part 1 — Height After Deletions

Given the root of an N-ary tree and a list of node values `toDelete`, delete the specified nodes and return the height of the resulting tree.

When deleting a node, promote all of its children to its parent. If a promoted child is also marked for deletion, apply the same rule recursively.

### Assumptions

- The tree is non-empty and all node values are unique.
- The root cannot be deleted.
- Height is measured in edges along the longest root-to-leaf path. A tree containing only its root has height `0`.
- Only the resulting height is required; the original tree does not need to be modified.

### Example 1

```text
Original tree:          After deleting 2:
       1                       1
      / \                    / | \
     2   3                  4  5  3
    / \
   4   5

toDelete = [2]
Output: 1
```

### Example 2

```text
       1
      / \
     2   3
     |   |
     4   5
     |
     6

toDelete = [2, 4]
Output: 2
```

The surviving paths are `1 -> 6` and `1 -> 3 -> 5`.

### Starter Code

```python
class Node:
    def __init__(self, val, children=None):
        self.val = val
        self.children = children if children else []


class Solution:
    def deleteAndFindHeight(self, root: Node, toDelete: list[int]) -> int:
        pass
```

### Target Complexity

Aim for O(N + D) time, where N is the number of nodes and D is the length of `toDelete`.

## Part 2 — Minimum Deletions to Limit Height

Given the root of an N-ary tree and a non-negative integer `k`, return the minimum number of nodes that must be deleted so that the resulting tree has height at most `k`.

Unlike Part 1, you choose which nodes to delete. The same child-promotion rules apply, and the root cannot be deleted. Every deletion costs one, regardless of the node's number of children.

### Example 1

```text
       1
       |
       2
      / \
     3   4

k = 1
Output: 1
```

Deleting node `2` promotes nodes `3` and `4` to the root, reducing the height to 1.

### Example 2

```text
       1
      / \
     2   3
     |   |
     4   5

k = 1
Output: 2
```

Both branches must be shortened. Deleting nodes `2` and `3` is one optimal solution.

### Example 3

```text
1 -> 2 -> 3 -> 4

k = 1
Output: 2
```

### Starter Code

```python
class Solution:
    def minDeletions(self, root: Node, k: int) -> int:
        pass
```

### Interview Discussion

- Explain why your algorithm returns the minimum number of deletions.
- Analyze its time and space complexity.
- Consider `k = 0`, a tree already within the height limit, and a tree with multiple deepest branches.
