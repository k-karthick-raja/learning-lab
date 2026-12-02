# Graphs

- Neteork of nodes.

- A graph is a non linear data structure consisting of ,
1. vertex(nodes) - represending objs
2. edges - represends the relationship between obs


Trees | Graphs
1. Cannott have the cycle | can have cycle
2. has hierarical structure (parent child relation) | No hierarical structure
3. conncted always | They can be connected or may not

## Types

1. Undirected graph - edge does not have a elirection
2. Directed graph - every edge  has a direction
3. Weighted graph - every edge has a weight or cost

## Methods for represent

1. Adjacents matrix  - if i and j are adjacent and have edge m[i][j] = 1 else m[i][j] = 0
2. Adjacents list

## Traversal

1. BFS - Breadth First Search

- Pick a starting node, push it to the queue, mark it as visited
- In every iteration pop out the node from the queue and put it into the answer also its unverified neighbours to queue

2. DFS - Depth First Search

- Start with a initial node mark it visited
- find the unvisited node and mark the current node
- repeat the steps until you find  and unvisited node
- backtrace and check for each node , if there any unexplored  