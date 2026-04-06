# Binary Tree Traversal Project
# CSC 223 - Module 5
# Your Name: Josh Richards

# This file contains the traversal results and reconstructed trees
# based on the project instructions.

# ------------------------------------------------------------------
# 1. Traversal Results for the Given Binary Tree
# ------------------------------------------------------------------

# Preorder Traversal (Root, Left, Right)
preorder_result = ["A", "B", "D", "E", "C", "F"]

# Inorder Traversal (Left, Root, Right)
inorder_result = ["D", "B", "E", "A", "F", "C"]

# Postorder Traversal (Left, Right, Root)
postorder_result = ["D", "E", "B", "F", "C", "A"]

# ------------------------------------------------------------------
# 2. Tree Reconstruction from Preorder + Inorder
# -------------------------------------------------------------------

# Given:
# Preorder: A B D E C F
# Inorder:  D B E A F C

# Reconstructed Tree Structure:
#         A
#        / \    
#       B   C
#      / \   \
#     D   E   F
#
# Explanation:
# - Preorder's first element (A) is the root.
# - Inorder splits into left subtree (D B E) and right subtree (F C).
# - Recursively applying the same logic yields the full tree above.

# ------------------------------------------------------------------
# 3. Tree Reconstruction from Postorder + Inorder
# ------------------------------------------------------------------

# Given:
# Postorder: J I L M N K H
# Inorder:   J I H L K M N

# Reconstructed Tree Structure:
#         H
#        / \
#       I   K
#      /   / \
#     J   L   N
#          \
#           M
#
# Explanation:
# - Postorder's last element (H) is the root.
# - Inorder splits into:
#       Left subtree:  J I
#       Right subtree: L K M N
# - Recursively reconstruct each side:
#       Left subtree root =  I (from postorder)
#       Right subtree root = K (from postorder)
# - Continuing splitting using inorder to assign children correctly.
