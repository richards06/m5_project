class TreeNode:
    def __init__(self, value: str):
        self.value = value
        self.left = None
        self.right = None
        
class BinaryExpressionTree:
    def __init__(self):
        self.root = None
        
    def is_empty(self) -> bool:
        return self.root is None
    
    def clear_tree(self) -> None:
        self.root = None
        
    def build_from_postfix(self, postfix: str) -> None:
        if not postfix:
            raise ValueError("Postfix expression cannot be empty.")
        
        stack = []
        tokens = postfix.split()
        
        for token in tokens:
            if token.isdigit():
                node = TreeNode(token)
                stack.append(node)
                
            elif token in {"+", "-", "*", "/"}:
                if len(stack) < 2:
                    raise ValueError(f"Too few operands for operator '{token}")
                
                right = stack.pop()
                left = stack.pop()
                
                node = TreeNode(token)
                node.left = left
                node.right = right
                
                stack.append(node)
                
            else:
                raise ValueError(f"Invalid token: {token}")
            
        if len(stack) != 1:
            raise ValueError("Invalid postfix expression: leftover token.")
        
        self.root = stack.pop()
        
    def _inorder(self, node, out):
        if node is None:
            return
        
        if node.left and node.right:
            out.append("(")
            
        self._inorder(node.left, out)
        out.append(node.value)
        self._inorder(node.right, out)
        
        if node.left and node.right:
            out.append(")")
            
    def infix_traversal(self) -> str:
        if self.is_empty():
            raise ValueError("Tree is empty.")
        
        out = []
        self._inorder(self.root, out)
        return "".join(out)
    
    def _postorder(self, node, out):
        if node is None:
            return
        
        self._postorder(node.left, out)
        self._postorder(node.right, out)
        out.append(node.value)
        
    def postfix_traversal(self) -> str:
        if self.is_empty():
            raise ValueError("Tree is empty.")
        
        out = []
        self._postorder(self.root, out)
        return " ".join(out)
    
    def _evaluate(self, node) -> float:
        if node.left is None and node.right is None:
            return float(node.value)
        
        op = node.value
        x = self._evaluate(node.left)
        y = self._evaluate(node.right)
        
        if op == "+":
            return x + y
        elif op == "-":
            return x - y
        elif op == "*":
            return x * y
        elif op == "/":
            if y == 0:
                raise ZeroDivisionError("Division by zero.")
            return x / y
        else:
            raise ValueError(f"Unsupported operator: {op}")
        
    def evaluate_tree(self) -> float:
        if self.is_empty():
            raise ValueError("Tree is empty.")
        return self._evaluate(self.root)
        