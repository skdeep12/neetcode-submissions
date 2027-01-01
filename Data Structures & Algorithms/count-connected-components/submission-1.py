class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        self.parent = [i for i in range(0,n)]
        for e in edges:
            self.union(e[0], e[1])
        ans = 0
        for i in range(0,n):
            if self.parent[i] == i:
                ans+=1
        return ans
    def union(self, a, b):
        p_a = self.find(a)
        p_b = self.find(b)

        if p_a < p_b:
            self.parent[p_b] = p_a
        else:
            self.parent[p_a] = p_b
         
    
    def find(self, a):
        if a == self.parent[a]:
            return a
        return self.find(self.parent[a])