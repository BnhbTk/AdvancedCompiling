from automaton import *

# In fact, a OOP model is already a DSL
auto=Automaton("buffer")
auto+=State("Empty")
auto+=State("Size1")
auto+=State("Size2")
auto.define_initial("Empty")
auto.define_transition("Empty","produce","Size1")
auto.define_transition("Size1","produce","Size2")
auto.define_transition("Size1","consume","Empty")
auto.define_transition("Size2","consume","Size1")

# Let's simulate the automaton
print(auto.simulate(8))
