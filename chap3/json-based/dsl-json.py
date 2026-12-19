import json

import jsonschema

from automaton import *


def build_automaton(file_name)->Automaton:
    with open("auto-schema.json") as f:
        schema=json.load(f)

    with open(file_name) as f:
        obj=json.load(f)

    jsonschema.validate(obj,schema)
    auto=Automaton(obj["name"])
    
    for state in obj["states"]:
        auto+=State(state["name"])
    
    for state in obj["states"]:
        if state["init"]:
            if auto.initial:
                raise ValueError("Only one initial state per automaton")
            else:
                auto.define_initial(state["name"])
        for transition in state["transitions"]:
            auto.define_transition(state["name"],transition["with"],transition["to"])
    return auto

auto=build_automaton("auto.json")
print(auto.simulate(8))
