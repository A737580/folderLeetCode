# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    leftVal=''
    rightVal=''
    def isSymmetric(self, root):
        if not root:
            return True
        
        h = self.height(root)-1
        
        for i in range(h):
            self.levelBypassL(root.left, i)

        for i in range(h):
            self.levelBypassR(root.right, i)
        return self.leftVal==self.rightVal

    def height(self,root):
        if not root:
            return 0
        l_height = self.height(root.left) 
        r_height = self.height(root.right) 

        return max(l_height, r_height) + 1
    
    def levelBypassR(self,root, level):
        if not root:
            self.rightVal+='n'
            return 
        if level==0:
            self.rightVal+=str(root.val)
        elif level > 0:
            self.levelBypassR(root.right, level - 1)
            self.levelBypassR(root.left, level - 1)
    
    def levelBypassL(self,root, level):
        if not root:
            self.leftVal+='n'
            return 
        if level==0:
            self.leftVal+=str(root.val)
        elif level > 0:
            self.levelBypassL(root.left, level - 1)
            self.levelBypassL(root.right, level - 1)