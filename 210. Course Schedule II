class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # build graph: pre -> course
        graph = [[] for _ in range(numCourses)]
        for course, pre in prerequisites:
            graph[pre].append(course)

        state = [0] * numCourses   # 0 = not visited, 1 = visiting, 2 = done
        order = []

        def dfs(node):
            if state[node] == 1:   # back on current path -> cycle
                return False
            if state[node] == 2:   # already done
                return True

            state[node] = 1
            for nxt in graph[node]:
                if not dfs(nxt):
                    return False
            state[node] = 2

            order.append(node)     # add when finished
            return True

        for course in range(numCourses):
            if not dfs(course):
                return []

        return order[::-1]         # reverse finish order
