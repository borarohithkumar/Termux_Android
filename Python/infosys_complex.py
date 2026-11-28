import sys
sys.setrecursionlimit(200000)
data = list(map(int, sys.stdin.read().split()))
if not data:
    print(0)
    sys.exit(0)
N, M, K = data[0], data[1], data[2]
Layers, Values = [], []
for i in range(3, N * 2 + 2, 2):
    Layers.append(data[i])
    Values.append(data[i + 1])
Edges = []
for i in range(3 + N * 2, (N + M) * 2 + 2, 2):
    Edges.append((data[i], data[i + 1]))
Graph = {i : [] for i in range(N)}
for u, v in Edges:
    Graph[u].append(v)
    Graph[v].append(u)
max_score = float('-inf')
def dfs(node, visited, score):
    global max_score
    max_score = max(max_score, score)
    visited[node] = True
    for neigh in Graph[node]:
        if visited[neigh] or Layers[neigh] < Layers[node]:
            continue
        dfs(neigh, visited, score + Values[neigh] - (Layers[neigh] - Layers[node]) ** 2)
    visited[node] = False
visited = [False] * N
for i in range(N):
    dfs(i, visited, Values[i])
print(max_score)
