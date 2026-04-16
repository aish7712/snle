from graph import Graph
from heap import MaxHeap
from hashmap import HashMap
from trie import Trie

g = Graph()
g.load_from_file("data/network.txt")

heap = MaxHeap()
trie = Trie()
hmap = HashMap()

# load trie + hashmap
for node in g.adj:
    trie.insert(node)
    hmap.insert(node, {"info": "basic depot"})

while True:
    print("\n===== SNLE =====")
    print("1. Display Network Summary")
    print("2. Find Shortest Path")
    print("3. Detect Cycles")
    print("4. Dispatch Package")
    print("5. Search Depot")
    print("6. Autocomplete")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        g.summary()

    elif choice == "2":
        s = input("Start node: ")
        e = input("End node: ")
        path, cost = g.dijkstra(s, e)
        print("Path:", path)
        print("Cost:", cost)

    elif choice == "3":
        print("Cycle exists:", g.has_cycle())

    elif choice == "4":
        p = int(input("Enter priority (number): "))
        heap.insert(p)
        print("Dispatched:", heap.extract_max())

    elif choice == "5":
        name = input("Enter depot name: ")
        print(hmap.search(name))

    elif choice == "6":
        prefix = input("Enter prefix: ")
        print(trie.autocomplete(prefix))

    elif choice == "7":
        break