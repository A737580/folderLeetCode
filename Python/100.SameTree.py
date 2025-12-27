class Solution(object):
    def isSameTree(self, p, q):
        """
        :type p: TreeNode
        :type q: TreeNode
        :rtype: bool
        """
        if(p==None and q!=None or p!=None and q==None):
            return False
        
        def subFunc(root,outp):
            if(root!=None):
                subFunc(root.left,outp)
                outp.append(root.val)       
                subFunc(root.right,outp)
            outp.append(None)

        outp=[]
        outp2=[]
        subFunc(p, outp)
        subFunc(q, outp2)
        return all(map(lambda x, y: x == y, outp, outp2))