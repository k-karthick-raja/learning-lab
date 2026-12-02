# Tree

- Folder Structure.

- We can't store nodes..

- A tree a non-linear, hierachical data structure consisting of nodes connected by edges.

1. Non-linear:

- Elements are not arranges in sequence.

2. Hierarchical Structure:

- Elements have relations parent and child.

3. Nodes:

- Each elements of tree.

4. Edges

- Connection between 2 Nodes.


## Terminology

1. Root Node:

- The top most node in the tree.

2. Parent Node:

- A node just above the node we checking for.

3. Child Node:

- A node just below the word we checking for.

4. Siblings:

- Nodes that have same parent node.

5. Leaf Node:

- Node that has no children.

6. Ancestor Node:

- Any Node that lies on  the path from the root node to that particular node.

7. Descendentst Node:

- Any node below a particular node.

8. Sub-Tree:

- Every node below root can from its own tree which...

9. Depth:

- Nomber of edges of the node from root.

10. Height:

- Number of edges in longest downwards path.

11. Level:

- Nodes moving below nodes having the same depth will be considered as same level.


**Needs to Remember**

- A tree with n Nodes has exactly n-1...
- Every Node except the root has a one parent.


## Types

1. Binary Tree:

- It is a tree which has the nodes which further can have atmost 2 children.

1. Left Child -> left
2. Right Child -> right

### Types of Binary Tree

1. Full Binary Tree:

- Every node has either zero children or two children.

2. COmplete Binary Tree:

- All the levels are completely filled except possibly the last one.

3. Perfect Binary Tree:

- All the nodes here have 2 childrens except the leaf.

4. Skewed Binary Tree:

- Each node has single child. it can be either 

1. left - every node has only left child skewed
2. right - every nodes has only right child skewed.
3. alternate - one left followd by right skewed


## Structure

left --> data --> right

## Traversal

- Go to every element in tree.

1. DFS
2. BFS

## Depth First Search (DFS)

- We go deep into one branch before moving to another

1. PreOrder Traversal:

- Root -> left -> right

2. InOrder Traversal:

- left -> Root -> right

3. PostOrder Traversal:

- left -> right -> Root

## Breadth First search (BFS)

- We will be going level by level and print the terms

1. LevelOrder Traversal:

- All elements having some depth with at same level