from binary_expression_tree import BinaryExpressionTree
def main():
    print("----- Binary Expression Tree -----\n")
    
    expressions = [
        "5 3 +",
        "8 2 - 3 +",
        "5 3 8 * +",
        "6 2 / 3 +",
        "5 8 + 3 -",
        "5 3 + 8 *",
        "8 2 3 * + 6 -",
        "5 3 8 * + 2 /",
        "8 2 + 3 6 * -",
        "5 3 + 8 2 / -"
    ]
    
    for expr in expressions:
        T = BinaryExpressionTree()
        T.build_from_postfix(expr)
        
        print("Infix Expression:", T.infix_traversal())
        print("Postfix Expression:", T.postfix_traversal())
        print("Evaluated Result:", T.evaluate_tree())
        print()
        
if __name__ == "__main__":
    main()