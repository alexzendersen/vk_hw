class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.balance_factor = 0


def fill_balance_factors(root):
    if root is None:
        return 0

    left_height = fill_balance_factors(root.left)
    right_height = fill_balance_factors(root.right)
    root.balance_factor = left_height - right_height

    return 1 + max(left_height, right_height)


root = TreeNode(8)
root.left = TreeNode(3)
root.left.left = TreeNode(1)
root.right = TreeNode(10)
fill_balance_factors(root)
print(root.balance_factor, root.left.balance_factor, root.right.balance_factor)
