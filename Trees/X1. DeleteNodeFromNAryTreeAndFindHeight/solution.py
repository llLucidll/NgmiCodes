class Node:
    def __init__(self, val, children=None):
        self.val = val
        self.children = children if children else []

class Solution:
    def deleteAndFindHeight(self, root: Node, toDelete: list[int]) -> int:
        toDelete = set(toDelete)

        def dfs(node, height):
            if not node.children:
                return height
            max_height = float('-inf')

            for child in node.children:
                child_height = dfs(child, height + 1) if child.val not in toDelete else dfs(child, height)
                max_height = max(max_height, child_height)
            
            return max_height

        return dfs(root, 0)

