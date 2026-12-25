# 987. Vertical Order Traversal of a Binary Tree
# https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/

class Solution:
    def solve(self, root, row, col, dic):
        if not root:
            return
        if col in dic:
            if row in dic[col]:
                dic[col][row].append(root.val)
            else:
                dic[col][row] = [root.val]
        else:
            dic[col] = {row: [root.val]}
        self.solve(root.left, row + 1, col - 1, dic)
        self.solve(root.right, row + 1, col + 1, dic)

    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        dic = {}
        self.solve(root, 0, 0, dic)
        dic = dict(sorted(dic.items(), key=lambda item: item[0]))
        ans = []
        for col in dic:
            d = dict(sorted(dic[col].items(), key=lambda item: item[0]))
            col_vals = []
            for row in d:
                col_vals.extend(sorted(d[row]))
            ans.append(col_vals)
        return ans

