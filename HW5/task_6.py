class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def mirror_tree(root):
    if root is None:
        return None

    root.left, root.right = root.right, root.left
    mirror_tree(root.left)
    mirror_tree(root.right)
    return root


root = TreeNode(8)
root.left = TreeNode(3)
root.right = TreeNode(10)
mirror_tree(root)
print(root.val, root.left.val, root.right.val)
