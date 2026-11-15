from collections import deque


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def is_complete(root):
    queue = deque([root])
    gap_found = False

    while queue:
        node = queue.popleft()

        if node is None:
            gap_found = True
            continue

        if gap_found:
            return False

        queue.append(node.left)
        queue.append(node.right)

    return True


root = TreeNode(8)
root.left = TreeNode(3)
root.right = TreeNode(10)
root.left.left = TreeNode(1)
print(is_complete(root))
