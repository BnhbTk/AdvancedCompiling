from ply import lex,yacc

##### classes for the AST #######  
class Node:
    def __str__(self):
        ...

class Cst(Node):
    def __init__(self,value:str):
        self.value:int=int(value)
    
    def __str__(self):
        return f"{self.value}"

class Var(Node):
    def __init__(self,name:str):
        self.name=name
    
    def __str__(self):
        return self.name

class BinaryOperator(Node):
    def __init__(self,child1:Node,child2:Node):
        self.child1=child1
        self.child2=child2
    
    def __str__(self):
        raise NotImplementedError()
    
class Add(BinaryOperator):
    def __str__(self):
        return f"Add({self.child1},{self.child2})"
    
class Mul(BinaryOperator):
    def __str__(self):
        return f"Mul({self.child1},{self.child2})"

class Sub(BinaryOperator):
    def __str__(self):
        return f"Sub({self.child1},{self.child2})"
    

class Div(BinaryOperator):
    def __str__(self):
        return f"Div({self.child1},{self.child2})"

class UMinus(Node):
    def __init__(self,child:Node):
        self.child=child
    
    def __str__(self):
        return f"UMinus({self.child1},{self.child2})"

##################################

tokens=("VAR","CST","PLUS","MUL","SUB","DIV","LP","RP")
t_VAR="[a-zA-Z][a-zA-Z0-9]*"
t_CST="[0-9]+"
t_PLUS=r"\+"
t_MUL=r"\*"
t_SUB="-"
t_DIV="/"
t_LP=r"\("
t_RP=r"\)"
t_ignore=" "

def t_error(t):
    raise ValueError(f"Illegal token {t}")

lex.lex()


precedence=(
    ("left","PLUS","SUB"),
    ("left","MUL","DIV"),
    ("nonassoc","UMINUS")
)
def p_e_1(p):
    "e : e PLUS e"
    p[0]=Add(p[1],p[3])

def p_e_2(p):
    "e : e MUL e"
    p[0]=Mul(p[1],p[3])

def p_e_3(p):
    "e : e SUB e"
    p[0]=Sub(p[1],p[3])
    
def p_e_4(p):
    "e : e DIV e"
    p[0]=Div(p[1],p[3])

def p_e_5(p):
    "e : LP e RP"
    p[0]=p[2]

def p_e_6(p):
    "e : SUB e %prec UMINUS"
    p[0]=UMinus(p[2])

def p_e_7(p):
    "e : CST"
    p[0]=Cst(p[1])

def p_e_8(p):
    "e : VAR"
    p[0]=Var(p[1])

def p_error(p):
    raise ValueError("Syntax error")

parser=yacc.yacc()

ast:Node=parser.parse("((2 * x - 3 * y) * (x + y + 6)) / (((x - 1) * (y + 2)) - (x / (y - 4)))")
print(ast)
