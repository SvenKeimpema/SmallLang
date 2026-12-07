import compiler

from .parser import Parser

if __name__ == "__main__":
    parser = Parser()
    program = compiler.compileProgram(parser.produceAST())
