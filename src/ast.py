from enum import IntEnum, auto


class NodeType(IntEnum):
    Program = auto()
    NumericLiteral = auto()
    Identifier = auto()
    BinaryExpr = auto()
    Function = auto()


class Stmt:
    def __init__(self):
        self.kind: NodeType | None = None


class Program(Stmt):
    def __init__(self):
        self.kind = NodeType.Program
        self.body: list[Stmt] = []


class Expr(Stmt):
    def __init__(self):
        pass


class BinaryExpr(Expr):
    def __init__(self):
        self.kind = NodeType.BinaryExpr
        self.left: Expr | None = None
        self.right: Expr | None = None
        self.operator: str = ""

    def setBinExpr(self, left, right, op):
        self.left = left
        self.right = right
        self.operator = op
        return self


class Identifier(Expr):
    def __init__(self):
        self.kind = NodeType.Identifier
        self.symbol: str | None = None


class Function(Expr):
    def __init__(self):
        self.kind = NodeType.Function
        self.funcType: str = ""
        self.end: int = -1
        self.right: Expr | None = None


class NumericLiteral(Expr):
    def __init__(self):
        self.kind = NodeType.NumericLiteral
        self.value: int

    def setValue(self, x):
        self.value = x
        return self

    def __str__(self):
        return str(self.value)
