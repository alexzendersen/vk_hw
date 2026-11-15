class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def kth_element(root, k, largest=False):
    if k < 1:
        raise ValueError("k должно быть положительным")

    stack = []
    node = root
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.right if largest else node.left

        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val

        node = node.left if largest else node.right

    raise ValueError("k больше числа узлов")


root = TreeNode(8)
root.left = TreeNode(3)
root.left.left = TreeNode(1)
root.right = TreeNode(10)
print(kth_element(root, 2))
print(kth_element(root, 2, largest=True))
