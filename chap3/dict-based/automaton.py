# This is Domain Logic for our DSL
from __future__ import annotations

import random
from dataclasses import dataclass, field

# For ease of implementation, we use dataclasses since attributes are clearly indicated
# and there is a straightforward mapping between dictionaries and dataclass instances

@dataclass
class State:
    name:str
    transitions:dict[str,State] = field(default_factory=dict)
    
    def add_transition(self,action:str,target:State):
        self.transitions[action]=target
    
@dataclass
class Automaton:
    name:str
    initial:State=None
    states:list[State] = field(default_factory=list)
    
    def lookup(self,state_name:str)->State:
        try:
            return next(s for s in self.states if s.name==state_name)
        except StopIteration:
            raise ValueError(f"Unknown state {state_name}")
    
    def add_state(self,state:State):
        if any(s.name==state.name for s in self.states):
            raise ValueError(f"A state may occur once ({state.name})")
        self.states.append(state)
    
    def __iadd__(self, state_name:State):
        self.add_state(state_name)
        return self
    
    def define_initial(self,state:str):
        self.initial=self.lookup(state)
    
    def define_transition(self,source:str,action:str,target:str):
        try:
            self.lookup(action)
        except ValueError:
            if action==self.name:
                raise ValueError("Actions should be different from automaton name")
        else:
            raise ValueError("Actions should be different from states' names")
        
        self.lookup(source).add_transition(action,self.lookup(target))
    
    def simulate(self,max_length:int)->list[str]:
        # This method simulate the FSA and produces a trace: a list
        # of strings corresponding to the executed actions. Note that
        # action selection is random
        trace=[]
        state=self.initial
        while len(trace)<max_length:
            actions=[action for action in state.transitions]
            if not actions:
                break
            act=random.choice(actions)
            trace.append(act)
            state=state.transitions[act]
        return trace

