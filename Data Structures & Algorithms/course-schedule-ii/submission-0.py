class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]

        in_degree = [0] * numCourses

        for course, pre_course in prerequisites:
            graph[pre_course].append(course)
            in_degree[course] += 1

        queue = collections.deque()

        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)
        
        taken_courses_order = []

        while queue:
            current_course = queue.popleft()
            taken_courses_order.append(current_course)

            for next_course in self.get_neighbors(current_course, graph):
                in_degree[next_course] -= 1
                if in_degree[next_course] == 0:
                    queue.append(next_course)

        if len(taken_courses_order) == numCourses:
            return taken_courses_order
        else:
            return []

    def get_neighbors(self, course, graph):
        return graph[course]
            