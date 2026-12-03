from ply import lex,yacc

### Classes for code generation
class ThreeCodeAddress:
    def __init__(self):
        self.counter=1
        self.code=[]
    
    ### The three code address generation has been delibertalty omitted from this solution
    ### It is up to the student to make the required implementation
        
class DotGenerator:
    def __init__(self):
        self.counter=1
        self.code=["digraph g {"]
    
    def insert_line(self,line:str):
        self.code.append(line)
    
    def insert_variable(self)->str:
        name=f"x{self.counter}"
        self.counter+=1
        return name
    
    def get_final_code(self):
        return "\n".join(self.code)+"\n}"

##### classes for the AST #######
class Node:
    def __str__(self):
        ...
    
    def generate_dot(self,dot_gen:DotGenerator):
        ...
    
    def generate_3_code_address(self,tca:ThreeCodeAddress)->str:
        ...

class Cst(Node):
    def __init__(self,value:str):
        self.value:int=int(value)
    
    def __str__(self):
        return f"{self.value}"
    
    def generate_dot(self,dot_gen:DotGenerator):
        name=dot_gen.insert_variable()
        dot_gen.insert_line(f'{name} [label="{self.value}" color=yellow style=filled]')
        return name
    
    def generate_3_code_address(self,tca:ThreeCodeAddress)->str:
        ...

class Var(Node):
    def __init__(self,name:str):
        self.name=name
    
    def __str__(self):
        return self.name
    
    def generate_dot(self,dot_gen:DotGenerator):
        name=dot_gen.insert_variable()
        dot_gen.insert_line(f'{name} [label="{self.name}" color=green style=filled]')
        return name
    
    def generate_3_code_address(self,tca:ThreeCodeAddress)->str:
        ...

class BinaryOperator(Node):
    def __init__(self,child1:Node,child2:Node):
        self.child1=child1
        self.child2=child2

    def _get_operation(self)->str:
        ...    
        
    def __str__(self):
        raise NotImplementedError()
    
    def generate_dot(self,dot_gen:DotGenerator):
        name=dot_gen.insert_variable()
        dot_gen.insert_line(f'{name} [label="{self._get_operation()}"]')
        n1=self.child1.generate_dot(dot_gen)
        n2=self.child2.generate_dot(dot_gen)
        dot_gen.insert_line(f"{name} -> {n1}")
        dot_gen.insert_line(f"{name} -> {n2}")
        return name
    
    def generate_3_code_address(self,tca:ThreeCodeAddress)->str:
        ...
    
class Add(BinaryOperator):
    def __str__(self):
        return f"Add({self.child1},{self.child2})"
    
    def _get_operation(self)->str:
        return "+"
    
class Mul(BinaryOperator):
    def __str__(self):
        return f"Mul({self.child1},{self.child2})"
    
    
    def _get_operation(self)->str:
        return "*"

class Sub(BinaryOperator):
    def __str__(self):
        return f"Sub({self.child1},{self.child2})"
    
    def _get_operation(self)->str:
            return "-"
    

class Div(BinaryOperator):
    def __str__(self):
        return f"Div({self.child1},{self.child2})"
    
    def _get_operation(self)->str:
        return "/"

class UMinus(Node):
    def __init__(self,child:Node):
        self.child=child
    
    def __str__(self):
        return f"UMinus({self.child1},{self.child2})"
    
    def generate_dot(self,dot_gen:DotGenerator):
        name=dot_gen.insert_variable()
        dot_gen.insert_line(f'{name} [label="-"]')
        n1=self.child.generate_dot(dot_gen)
        dot_gen.insert_line(f"{name} -> {n1}")
        return name

################################## The scanner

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

######## The pareser along with AST building process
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

# ast:Node=parser.parse("((2 * x - 3 * y) * (x + y + 6)) / (((x - 1) * (y + 2)) - (x / (y - 4)))")
ast:Node=parser.parse("(x+z)*(y-1)/(8+z)")

dg=DotGenerator()
ast.generate_dot(dg)
print(dg.get_final_code())
