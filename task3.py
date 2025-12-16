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


def sum_values(root):
    # Якщо вузол порожній, повертаємо 0
    if root is None:
        return 0

    # Сума значень = значення поточного вузла + сума зліва + сума справа
    return root.val + sum_values(root.left) + sum_values(root.right)


if __name__ == "__main__":
    # Створення дерева та заповнення даними
    root = Node(5)
    root = insert(root, 3)
    root = insert(root, 2)
    root = insert(root, 4)
    root = insert(root, 7)
    root = insert(root, 6)
    root = insert(root, 8)

    total_sum = sum_values(root)
    print(f"Сума всіх значень в дереві: {total_sum}")
