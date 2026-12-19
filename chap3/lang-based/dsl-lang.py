from __future__ import annotations

import re

import jinja2
from ply import lex, yacc

######### Data structures for the AST and code generation

# This class is used to generate the Python code
# It is used in the case of code generation based on inheritance
class PythonGenerator:
    def __init__(self):
        self.code=[]
    
    def add_line(self,line:str):
        self.code.append(line)
    
    def get_final_code(self):
        return "\n".join(self.code)

# This class is used to generate the Python code
# It is used in the case of code generation based on visitor design pattern
class AST_Visitor:
    # The node to visit, and context is extra data that can be need by some nodes
    def visit(self,node:AST_Node,*context):
        raise NotImplementedError


# The classes of the AST start here. The class AST_Node is used a super class for all classes
# It declares the visitor (as required in the Visitor Design Pattern Protocol)
class AST_Node:
    def accept(self,v:AST_Visitor,*context):
        raise NotImplementedError

# This class represent the root node of the AST
# It contains the code to make the semantic analysis
class AST_Machine(AST_Node):
    def __init__(self,name:str):
        self.name=name
        self.initial:str=None
        self.concepts:list[AST_Concept]=[] # the concepts field is a temporary field used to store information about the parser program
        self.states:list[AST_State]=[]
    
    # To search for states
    def lookup(self,state_name:str)->AST_State|None:
        return next(s for s in self.states if s.name==state_name) or None 
    
    # The semantic analysis (check the slides to see what verification are made)
    def verify_semantic(self):
        states=[c.name for c in self.concepts if type(c) is AST_State]
        if self.name in states:
            raise ValueError("A state cannot have the same name as the machine")
        counts=[(s,states.count(s)) for s in set(states)]
        try:
            duplicate=next(s for s,e in counts if e>1)
            raise ValueError(f"Duplicate definition of {duplicate}")
        except StopIteration:
            pass
        
        for concept in self.concepts:
            if type(concept) is AST_Init:
                if self.initial:
                    raise ValueError("One initial state is possible for a machine")
                else:
                    if concept.name not in states:
                        raise ValueError(f"Unknown state {concept.name}")
                    self.initial=concept.name
            else:
                state=AST_State(concept.name)
                self.states.append(state)
                for tr in concept.transitions:
                    if tr.action==self.name or tr.action in states:
                        raise ValueError(f"Action name {tr.action} cannot be used as a machine or state name")
                    if tr.target not in states:
                        raise ValueError(f"Unknown state {tr.target}")
                    state.transitions.append(AST_Transition(tr.action,tr.target))
        if not self.initial:
            raise ValueError("An initial state should be declared")
    
    # This method is used to generate the Python code by using Jinja
    # It uses the pattern declared in model
    def generate_with_jinja(self):
        print(len(self.states))
        model="""auto=Automaton("{{ast.name}}")
        {%- for st in ast.states %}
        auto+=State("{{st.name}}")
        {%- endfor %}
        auto.set_init("{{ast.initial}}")
        {%- for st in ast.states %}
        {%- for tr in st.transitions %}
        auto.set_transition("{{st.name}}","{{tr.action}}","{{tr.target}}")
        {%- endfor %}
        {%- endfor %}
        """
        template=jinja2.Template(re.sub(r"\n +","\n",model))
        return template.render({"ast":self})
    
    # This method generates the Python code using the inheritance. It is a recursive method
    def generate_with_inheritance(self,pg:PythonGenerator,*args):
        pg.add_line(f'auto=Automaton("{self.name}")')
        pg.add_line(f'auto.set_init("{self.initial}")')
        # First generate the states
        for st in self.states:
            st.generate_with_inheritance(pg)
        
        # Then the transitions
        for st in self.states:
            for tr in st.transitions:
                tr.generate_with_inheritance(pg,st.name)
    
    # This method implements the Visitor Design Patter Protocol. The visitor first visits the machine
    # then all the states, then the transitions of all states
    def accept(self,v:AST_Visitor,*context):
        v.visit(self,*context)
        for st in self.states:
            st.accept(v,*context,self)
        
        for st in self.states:
            for tr in st.transitions:
                tr.accept(v,*context,self,st)
        
        
# This class is abstract
class AST_Concept(AST_Node):
    pass

# This class is used to store information about initial states
# Its instances won't appear in the final AST
class AST_Init(AST_Concept):
    def __init__(self,name:str):
        self.name:str=name

# This class represents a state
class AST_State(AST_Concept):
    def __init__(self,name:str):
        self.name=name
        self.transitions:list[AST_Transition]=[]
    
    # This method is used in the case of code generation based on inheritance
    def generate_with_inheritance(self,pg:PythonGenerator,*args):
        pg.add_line(f'auto+=State("{self.name}")')

    # Implement the Visitor Design Pattern
    def accept(self,v:AST_Visitor,*context):
        v.visit(self,*context)

# This class represents a transition
class AST_Transition:
    def __init__(self,action:str,target:str):
        self.action:str=action
        self.target:str=target

    # This method is used in the case of code generation based on inheritance. Here we need information
    # from the state (they are passed through the argument *args)
    def generate_with_inheritance(self,pg:PythonGenerator,*args):
        pg.add_line(f'auto.define_transition("{args[0]}","{self.action}","{self.target}")')
    
    # Implement the Visitor Design Pattern. A transition needs information from the state (they are passed through the argument *context)
    def accept(self,v:AST_Visitor,*context):
        v.visit(self,*context)
        
class CodeGenerationVisitor(AST_Visitor):
    def __init__(self):
        self.code=[]
    
    def visit(self,node:AST_Node,*context):
        match node:
            case AST_Machine():
                self.code.append(f'auto=Automaton("{node.name}")')
                self.code.append(f'auto.set_init("{node.initial}")')
            case AST_State():
                self.code.append(f'auto+=State("{node.name}")')
            case AST_Transition():
                self.code.append(f'auto.define_transition("{context[1].name}","{node.action}","{node.target}")')
    
    def get_final_code(self):
        return "\n".join(self.code)
    


# Beginning of the compiler

tokens=("MACHINE","INIT","LB","RB","ARROW","ID")
t_LB=r"\{"
t_RB=r"\}"
t_ARROW="->"

def t_ID(t):
    "[a-zA-Z_][a-zA-Z_0-9]*"
    if t.value=="machine":
        t.type="MACHINE"
    elif t.value=="init":
        t.type="INIT"
    return t

t_ignore=" \t\n\r"


def t_error(t):
    raise ValueError(f"Illegal character {t.value}")

lex.lex()

def p_spec(p):
    "spec : MACHINE ID LB body RB"
    machine=AST_Machine(p[1])
    machine.concepts=p[4]
    p[0]=machine

def p_body(p):
    """body : body concept
    |
    """
    if len(p)==1:
        p[0]=[]
    else:
        p[0]=p[1]+[p[2]]

def p_concept(p):
    """concept : INIT ID
    | ID LB transitions RB
    """
    if len(p)==3:
        p[0]=AST_Init(p[2])
    else:
        for tr in p[3]:
            tr.source=p[1]
        st=AST_State(p[1])
        st.transitions=p[3]
        p[0]=st

def p_transitions(p):
    """transitions : transitions one_transition
    |
    """
    if len(p)==1:
        p[0]=[]
    else:
        p[0]=p[1]+[p[2]]

def p_one_transition(p):
    """one_transition : ID ARROW ID"""
    p[0]=AST_Transition(p[1],p[3])

def p_error(p):
    raise ValueError("Syntax error")

parser=yacc.yacc()

with open("prod-cons.autolang") as f:
    prg=f.read()

ast:AST_Machine=parser.parse(prg)
ast.verify_semantic()

# In case we use Jinja
#print(ast.generate_with_jinja())

# In case we inheritance
# pg=PythonGenerator()
# ast.generate_with_inheritance(pg)
# print(pg.get_final_code())

# In case we use visitor
# Note that we have only defined a visitor for code generation. In fact we can define
# a visitor for everything, even for the semantic analysis made above. It is sufficient to
# declare a new visitor.
cgv=CodeGenerationVisitor()
ast.accept(cgv)
print(cgv.get_final_code())
