class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def is_mirror(a, b):
    if a is None and b is None:
        return True

    if a is None or b is None:
        return False

    if a.val != b.val:
        return False

    return is_mirror(a.left, b.right) and is_mirror(a.right, b.left)


def is_symmetric(root):
    if root is None:
        return True

    return is_mirror(root.left, root.right)


root = TreeNode(3)
root.left = TreeNode(8)
root.right = TreeNode(8)
root.left.left = TreeNode(9)
root.right.right = TreeNode(9)
print(is_symmetric(root))
