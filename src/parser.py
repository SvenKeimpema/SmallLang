from .ast import BinaryExpr, Expr, Function, Identifier, NumericLiteral, Program, Stmt
from .lex import Token, lex_file, operators


class Parser:
    def __init__(self):
        self.tokens = []

    def notEOF(self) -> bool:
        return self.tokens[0].type != operators.EOF

    def at(self) -> Token:
        return self.tokens[0]

    def eat(self) -> Token:
        return self.tokens.pop(0)

    def produceAST(self) -> Program:
        self.tokens = lex_file()
        program = Program()

        while self.notEOF():
            program.body.append(self.parse_stmt())

        return program

    def parse_stmt(self) -> Stmt:
        return self.parse_func()

    def parse_func(self):
        if self.at().type == operators.FUNCTION:
            tok = self.eat()
            func = Function()
            func.funcType = tok.func
            if tok.func in ["print", "if"]:
                right = self.parse_expr()
                func.right = right
            return func
        else:
            return self.parse_expr()

    def parse_expr(self) -> Expr:
        return self.parse_additive_expr()

    def parse_additive_expr(self) -> Expr:
        left = self.parse_multiplicitive_expr()

        while self.at().value == "+" or self.at().value == "-":
            op = self.eat().value
            right = self.parse_multiplicitive_expr()
            left = BinaryExpr().setBinExpr(left, right, op)

        return left

    def parse_multiplicitive_expr(self) -> Expr:
        left = self.parsePrimeExpr()

        while self.at().value == "*" or self.at().value == "/":
            op = self.eat().value
            right = self.parsePrimeExpr()
            left = BinaryExpr().setBinExpr(left, right, op)

        return left

    def parsePrimeExpr(self):
        tk = self.at().type

        match tk:
            case operators.IDENTIFIER:
                identifier = Identifier()
                identifier.symbol = self.eat().value
                return identifier
            case operators.INT:
                identifier = NumericLiteral()
                identifier.value = self.eat().value
                return identifier
            case operators.OPENPAREN:
                self.eat()
                value = self.parse_expr()
                self.eat()
                return value
            case _:
                assert False, "token unimplemented: " + str(tk)
