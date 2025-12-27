class Solution(object):
    
    def inorderTraversal(self, root):
        """
        :type root: TreeNode
        :rtype: List[int]
        """
        def subFunc(root,outp):
            if(root!=None):
                subFunc(root.left,outp)
                outp.append(root.val)       
                subFunc(root.right,outp)
        outp=[]
        subFunc(root, outp)
        return outp