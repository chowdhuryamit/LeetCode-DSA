# 173. Binary Search Tree Iterator
# https://leetcode.com/problems/binary-search-tree-iterator/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: TreeNode | None):
        self.root=root
        self.storedValue=[]
        self.idx=0
        self.getInorder(self.root,self.storedValue)

    def getInorder(self,root,storedValue):
        if(not root):
            return
        self.getInorder(root.left,storedValue)
        storedValue.append(root.val)
        self.getInorder(root.right,storedValue)        

    def next(self) -> int:
        ans=self.storedValue[self.idx]
        self.idx+=1
        return ans
        

    def hasNext(self) -> bool:
        if(len(self.storedValue)<=self.idx):
            return False
        else:
            return True       


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()
