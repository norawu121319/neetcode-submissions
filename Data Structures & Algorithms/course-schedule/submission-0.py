import collections
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for i in range(numCourses)]

        in_degree = [0] * numCourses

        for course, pre_course in prerequisites:
            graph[pre_course].append(course)
            in_degree[course] += 1

        queue = collections.deque()

        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)

        taken_courses = 0

        while queue:
            current_course = queue.popleft()
            taken_courses += 1

            for next_course in self.get_neighbors(current_course, graph):
                in_degree[next_course] -= 1
                if in_degree[next_course] == 0:
                    queue.append(next_course)

        return True if taken_courses == numCourses else False


    def get_neighbors(self, course, graph):
        return graph[course]
