class SegmentTree:
    """Tracks which of n slots are still available.

    Each leaf holds 1 while its slot is available and 0 once taken, and each
    internal node holds the count of available slots below it. That makes
    "take the k-th available slot" a single O(log n) walk down the tree.
    """

    def __init__(self, size):
        self.size = size
        self.tree = [0] * (4 * max(size, 1))
        if size:
            self._build(1, 0, size - 1)

    def _build(self, node, start, end):
        if start == end:
            self.tree[node] = 1
            return
        mid = (start + end) // 2
        self._build(2 * node, start, mid)
        self._build(2 * node + 1, mid + 1, end)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def remaining(self):
        return self.tree[1] if self.size else 0

    def take(self, k):
        """Remove the k-th available slot (0-based) and return its index."""
        if not 0 <= k < self.remaining():
            raise IndexError(f"only {self.remaining()} slots left, asked for #{k}")
        return self._take(1, 0, self.size - 1, k)

    def _take(self, node, start, end, k):
        self.tree[node] -= 1
        if start == end:
            return start
        mid = (start + end) // 2
        left = self.tree[2 * node]
        if k < left:
            return self._take(2 * node, start, mid, k)
        return self._take(2 * node + 1, mid + 1, end, k - left)
