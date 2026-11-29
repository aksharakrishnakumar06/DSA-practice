class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        uf = UnionFind(n)
        ans: list[bool] = []

        for u, v in requests:
            pu, pv = uf.find(u), uf.find(v)

            if pu == pv:
                ans.append(True)
                continue

            can_befriend = True
            for x, y in restrictions:
                px, py = uf.find(x), uf.find(y)
                if (px == pu and py == pv) or (px == pv and py == pu):
                    can_befriend = False
                    break

            if can_befriend:
                uf.union(pu, pv)
                ans.append(True)
            else:
                ans.append(False)

        return ans
