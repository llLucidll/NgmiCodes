# minimum deletions to reduce N-ary tree height
# algorithm is greedy to nodes closer to the root!


class Node:
    def __init__(self, val: int, children):
        self.val = val
        self.children = [] if not children else children

class Solution:
    def minDeletions(self, root: Node, k: int) -> set[int]:
        heights = {}
        result = set()

        def calculate_height(node):
            if node is None:
                return 0
            
            height = 0
            for child in node.children:
                height = max(height, calculate_height(child) + 1)

            heights[node] = height
            return height
        
        def dfs(node, req):
            if heights[node] <= req:
                return
            
            result.add(node.val)
            for child in node.children:
                dfs(child, req)

        calculate_height(root)
        for child in root.children:
            dfs(child, k - 1)
        return result



