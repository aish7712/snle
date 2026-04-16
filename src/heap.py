class MaxHeap:
    def __init__(self):
        self.data = []

    def insert(self, item):
        self.data.append(item)

    def extract_max(self):
        if len(self.data) == 0:
            return None

        max_val = self.data[0]
        for x in self.data:
            if x > max_val:
                max_val = x

        self.data.remove(max_val)
        return max_val

    def peek(self):
        if len(self.data) == 0:
            return None
        return max(self.data)

    def is_empty(self):
        return len(self.data) == 0