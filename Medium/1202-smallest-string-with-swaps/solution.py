class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        dsu = DSU(n)
        for a, b in pairs:
            dsu.union(a, b)

        # Group indices by their connected component root
        components: dict[int, list[int]] = {}
        for idx in range(n):
            root = dsu.find(idx)
            components.setdefault(root, []).append(idx)

        result = list(s)
        for idxs in components.values():
            # idxs are already visited in ascending order 0..n-1
            chars = sorted(result[i] for i in idxs)
            for idx, ch in zip(idxs, chars):
                result[idx] = ch

        return "".join(result)
