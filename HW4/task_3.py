class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def min_depth(root):
    if root is None:
        return 0

    level = [root]
    depth = 1

    while level:
        next_level = []

        for node in level:
            if node.left is None and node.right is None:
                return depth

            if node.left is not None:
                next_level.append(node.left)
            if node.right is not None:
                next_level.append(node.right)

        level = next_level
        depth += 1


root = TreeNode(11)
root.left = TreeNode(8)
root.left.left = TreeNode(2)
root.right = TreeNode(16)
print(min_depth(root))
