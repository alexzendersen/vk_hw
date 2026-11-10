class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def build_tree(arr, i=0):
    if i >= len(arr) or arr[i] is None:
        return None

    root = TreeNode(arr[i])
    root.left = build_tree(arr, 2 * i + 1)
    root.right = build_tree(arr, 2 * i + 2)
    return root


arr = [21, 19, 18, 11, 12, 15, 16, 9, 8, 10]
root = build_tree(arr)
print(root.val, root.left.val, root.right.val)
