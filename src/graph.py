class Graph:
    def __init__(self):
        self.adj = {}  # adjacency list

    def add_node(self, node):
        if node not in self.adj:
            self.adj[node] = []

    def add_edge(self, u, v, w):
        self.add_node(u)
        self.add_node(v)
        self.adj[u].append((v, w))

    def load_from_file(self, path):
        try:
            with open(path, "r") as file:
                mode = ""

                for line in file:
                    line = line.strip()
                    if line == "":
                        continue

                    if line == "NODES":
                        mode = "nodes"
                        continue
                    elif line == "EDGES":
                        mode = "edges"
                        continue

                    if mode == "nodes":
                        nodes = line.split()
                        for n in nodes:
                            self.add_node(n)
                    elif mode == "edges":
                        try:
                            parts = line.split()
                            u = parts[0]
                            v = parts[1]
                            w = int(parts[2])
                            self.add_edge(u, v, w)
                        except (IndexError, ValueError):
                            print(f"Skipping invalid edge: {line}")
        except FileNotFoundError:
            print(f"File not found: {path}")
        except Exception as e:
            print(f"Error loading file: {e}")

    def summary(self):
        nodes = len(self.adj)
        edges = 0
        for n in self.adj:
            edges += len(self.adj[n])

        print("Nodes:", nodes)
        print("Edges:", edges)

    def dijkstra(self, start, end):
        if start not in self.adj or end not in self.adj:
            return None, float("inf")

        dist = {node: float("inf") for node in self.adj}
        dist[start] = 0
        prev = {}
        visited = []

        while len(visited) < len(self.adj):
            min_node = None
            min_dist = float("inf")

            for node in self.adj:
                if node not in visited and dist[node] < min_dist:
                    min_dist = dist[node]
                    min_node = node

            if min_node is None:
                break

            visited.append(min_node)

            for neighbor, weight in self.adj[min_node]:
                if neighbor not in dist:
                    continue
                new_dist = dist[min_node] + weight
                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist
                    prev[neighbor] = min_node

        # build path if reachable
        if dist[end] == float("inf"):
            return None, float("inf")

        path = []
        cur = end
        while cur is not None:
            path.append(cur)
            if cur == start:
                break
            cur = prev.get(cur)
        else:
            return None, float("inf")  # didn't reach start

        path.reverse()
        return path, dist[end]

    def has_cycle(self):
        color = {}

        for node in self.adj:
            color[node] = "WHITE"

        def dfs(node):
            color[node] = "GRAY"

            for neighbor, _ in self.adj[node]:
                if color[neighbor] == "GRAY":
                    return True
                if color[neighbor] == "WHITE":
                    if dfs(neighbor):
                        return True

            color[node] = "BLACK"
            return False

        for node in self.adj:
            if color[node] == "WHITE":
                if dfs(node):
                    return True

        return False