class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def is_same_tree(a, b):
    if a is None and b is None:
        return True

    if a is None or b is None:
        return False

    if a.val != b.val:
        return False

    return is_same_tree(a.left, b.left) and is_same_tree(a.right, b.right)


a = TreeNode(8)
a.left = TreeNode(3)
b = TreeNode(8)
b.left = TreeNode(3)
print(is_same_tree(a, b))
