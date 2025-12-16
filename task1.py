class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

    def __str__(self, level=0, prefix="Root: "):
        ret = "\\t" * level + prefix + str(self.val) + "\\n"
        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")
        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")
        return ret


def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root


def find_max(root):
    # Якщо дерево порожнє, повертаємо None
    if root is None:
        return None

    current = root
    # Найбільше значення знаходиться в найправішому вузлі
    while current.right:
        current = current.right

    return current.val


if __name__ == "__main__":
    # Створення дерева та заповнення даними
    root = Node(5)
    root = insert(root, 3)
    root = insert(root, 2)
    root = insert(root, 4)
    root = insert(root, 7)
    root = insert(root, 6)
    root = insert(root, 8)

    print("Дерево:")
    print(root)

    max_val = find_max(root)
    print(f"Найбільше значення в дереві: {max_val}")
