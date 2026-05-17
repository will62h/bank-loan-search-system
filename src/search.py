class Node:
    def __init__(self, key):
        self.key = key
        self.values = []
        self.left = None
        self.right = None

    def __len__(self):
        total = len(self.values)
        if self.left:
            total += len(self.left)
        if self.right:
            total += len(self.right)
        return total

    def lookup(self, key):
        if key == self.key:
            return self.values
        elif key < self.key and self.left:
            return self.left.lookup(key)
        elif key > self.key and self.right:
            return self.right.lookup(key)
        else:
            return []
        
    def get_sorted_values(
        self,
        metric="loan_amount"
    ):
        return sorted(
            self.values,
            key=lambda loan: getattr(
                loan,
                metric
            )
        )

class BST:
    """
    Binary search tree indexed by loan interest rate.
    Each node stores one or more loans sharing the same rate.
    """
    def __init__(self):
        self.root = None

    def add(self, key, val):
        if self.root is None:
            self.root = Node(key)
            self.root.values.append(val)
            return
    
        current = self.root
        
        while True:
            if key == current.key:
                current.values.append(val)
                return
            elif key < current.key:
                if current.left is None:
                    current.left = Node(key)
                    current.left.values.append(val)
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(key)
                    current.right.values.append(val)
                    return
                current = current.right

    def _dump(self, node):
        if node is None:
            return []
        return (
            self._dump(node.left)
            + [(node.key, node.values)]
            + self._dump(node.right)
        )

    def dump(self):
        return self._dump(self.root)

    def __getitem__(self, key):
        if self.root is None:
            return []
        return self.root.lookup(key)

