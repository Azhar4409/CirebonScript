from cirebon.lexer import tokenize
from cirebon.interpreter import Interpreter
import sys

with open(sys.argv[1]) as f:
    code = f.read()

tokens = tokenize(code)
interpreter = Interpreter()
interpreter.run(tokens)
