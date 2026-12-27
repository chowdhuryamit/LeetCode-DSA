# 297. Serialize and Deserialize Binary Tree
# https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        if(not root):
            return ""
        ans=""
        queue=[root]
        while(queue):
            node=queue.pop(0)
            if(not node):
                ans+='N,'
            else:
                ans+=str(node.val)+','
                if(node.left):
                    queue.append(node.left)
                if(not node.left):
                    queue.append(None)
                if(node.right):
                    queue.append(node.right)
                if(not node.right):
                    queue.append(None)
        return ans        

    def solve(self,order):
        queue=[]
        root=TreeNode(order[0])
        queue.append(root)
        idx=1
        while(queue):
            node=queue.pop(0)
            if(idx<len(order) and order[idx]!='N'):
                temp=TreeNode(int(order[idx]))
                node.left=temp
                queue.append(temp)
                idx+=1
            elif(idx<len(order) and order[idx]=='N'):
                idx+=1
            if(idx<len(order) and order[idx]!='N'):
                temp=TreeNode(int(order[idx]))
                node.right=temp
                queue.append(temp)
                idx+=1
            elif(idx<len(order) and order[idx]=='N'):
                idx+=1        
        return root        
                   

    def deserialize(self, data):
        if(len(data)==0):
            return None 
        order=data.split(",")
        order.pop()
        return self.solve(order)
        

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))
