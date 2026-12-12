#Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?
import heapq
from collections import defaultdict
def main():

    fre = defaultdict(int) 

    with open("input.txt", "r", encoding="utf-8") as file:
        for line in file:
            #do somethign
            line = line.rstrip("\n")
            fre[line] += 1

    heap = []

    for key, vals in fre.items():
        heapq.heappush(heap, (vals, int(key)))

        if len(heap) > 3:
            heapq.heappop(heap)

    print("3 most freq ids: ", heap)

    print("prod: ", str(heap[0][1] * heap[1][1] * heap[2][1]))



main()


