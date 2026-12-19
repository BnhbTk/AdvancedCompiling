import xmlschema

from automaton import *


def build_automaton(file_name)->Automaton:
    # The XSD schema is used as a "grammar" to validate the structure of the "program"
    schema = xmlschema.XMLSchema('dsl-schema.xsd')
    resource = xmlschema.XMLResource(file_name)

    schema.validate(resource)

    root = resource.root # corresponds to <machine...>
    auto=Automaton(root.attrib["name"])

    # Create states
    for child in root:
        auto+=State(child.attrib["name"])
    
    # Create the transitions
    for child in root:
        # Try to set the initial state
        if child.attrib["init"]:
            if auto.initial=="true":
                raise ValueError("Only one initial is possible")
            else:
                auto.define_initial(child.attrib["name"])
        for tr in child[0]:
            auto.define_transition(child.attrib["name"],tr.attrib["with"],tr.attrib["to"])
    return auto

auto=build_automaton("auto.xml")
print(auto.simulate(8))
