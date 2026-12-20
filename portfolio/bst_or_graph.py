"""
Modul 4 - Qeyri-xətti struktur: Binary Search Tree (balanslaşdırılmamış).

Bütün əməliyyatlar ITERATİVDİR (rekursiyasız): sıralı daxiletmədə ağac
"xətti" olur və rekursiya dərinliyi limitini (RecursionError) aşmaq olardı.
"""


class BSTNode:
    __slots__ = ("key", "value", "left", "right")

    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self._size = 0

    def __len__(self):
        return self._size

    def insert(self, key, value=None):
        """Yeni açar -> True; mövcud açar -> value yenilənir, False.
        Orta Θ(log n), pis O(n) (sıralı giriş)."""
        if self.root is None:
            self.root = BSTNode(key, value)
            self._size = 1
            return True
        cur = self.root
        while True:
            if key == cur.key:
                cur.value = value
                return False
            if key < cur.key:
                if cur.left is None:
                    cur.left = BSTNode(key, value)
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = BSTNode(key, value)
                    break
                cur = cur.right
        self._size += 1
        return True

    def _find(self, key):
        cur = self.root
        while cur is not None and cur.key != key:
            cur = cur.left if key < cur.key else cur.right
        return cur

    def search(self, key, default=None):
        node = self._find(key)
        return default if node is None else node.value

    def __contains__(self, key):
        return self._find(key) is not None

    def min_key(self):
        if self.root is None:
            raise ValueError("boş ağac")
        cur = self.root
        while cur.left is not None:
            cur = cur.left
        return cur.key

    def max_key(self):
        if self.root is None:
            raise ValueError("boş ağac")
        cur = self.root
        while cur.right is not None:
            cur = cur.right
        return cur.key

    def delete(self, key):
        """Silmə (0/1/2 uşaq halları). Silinibsə True."""
        parent, cur = None, self.root
        while cur is not None and cur.key != key:
            parent = cur
            cur = cur.left if key < cur.key else cur.right
        if cur is None:
            return False
        if cur.left is not None and cur.right is not None:
            succ_parent, succ = cur, cur.right          # in-order varis
            while succ.left is not None:
                succ_parent, succ = succ, succ.left
            cur.key, cur.value = succ.key, succ.value
            parent, cur = succ_parent, succ              # indi varisi silirik
        child = cur.left if cur.left is not None else cur.right
        if parent is None:
            self.root = child
        elif parent.left is cur:
            parent.left = child
        else:
            parent.right = child
        self._size -= 1
        return True

    def height(self):
        """Boş ağac 0, tək düyün 1. Iterativ DFS - O(n)."""
        if self.root is None:
            return 0
        best = 0
        stack = [(self.root, 1)]
        while stack:
            node, depth = stack.pop()
            if depth > best:
                best = depth
            if node.left is not None:
                stack.append((node.left, depth + 1))
            if node.right is not None:
                stack.append((node.right, depth + 1))
        return best

    def inorder(self):
        """Açarlar artan sırada (iterativ generator)."""
        return self.items_from(None)

    def items_from(self, lower):
        """İlk açar >= lower olan yerdən başlayaraq artan sırada (key, value).
        lower=None -> bütün ağac. Prefiks axtarışı üçün əsasdır."""
        stack = []
        cur = self.root
        while cur is not None:
            if lower is None or cur.key >= lower:
                stack.append(cur)
                cur = cur.left
            else:
                cur = cur.right
        while stack:
            node = stack.pop()
            yield node.key, node.value
            cur = node.right
            while cur is not None:       # sağ alt-ağacın hamısı >= lower
                stack.append(cur)
                cur = cur.left


if __name__ == "__main__":
    t = BST()
    for k in [50, 30, 70, 20, 40, 60, 80]:
        t.insert(k, str(k))
    print("inorder:", [k for k, _ in t.inorder()], "| hündürlük:", t.height())
    t.delete(50)
    print("50 silindi:", [k for k, _ in t.inorder()])
