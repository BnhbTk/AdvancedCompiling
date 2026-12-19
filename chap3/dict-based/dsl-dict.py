from automaton import *


def build_automaton(autom_obj:dict):
    auto=Automaton(autom_obj["name"])
    
    # First create states
    for state_name in autom_obj["states"]:
        auto+=State(state_name)
    
    # Then define the initial state
    auto.define_initial(autom_obj["initial"])
    
    # Now set the transitions
    for state_name,transitions in autom_obj["states"].items():
        for act,target in transitions.items():
            auto.define_transition(state_name,act,target)
    return auto

#### Here is example of the DSL (based on Dict)
buf_autom={
    "name":"buffer",
    "initial":"Empty",
    "states":{
        "Empty":{
            "produce":"Size1"
        },
        "Size1":{
            "produce":"Size2",
            "consume":"Empty"
        },
        "Size2":{
            "consume":"Size1"
        }
    }
}

# Let's test the automaton
auto=build_automaton(buf_autom)
print(auto.simulate(8))
