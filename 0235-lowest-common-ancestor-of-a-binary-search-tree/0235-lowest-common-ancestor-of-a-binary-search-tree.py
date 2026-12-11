# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
       
        def hasLCA(r, p, q):
            if not r :
                return
            rval = r.val
            pval = p.val
            qval = q.val
            if pval <= rval <= qval or  qval <= rval <= pval :
                return r
            if pval < rval and qval< rval:
                return hasLCA(r.left, p , q)
            else:
                return hasLCA(r.right, p, q)
        return hasLCA(root, p, q)

            
