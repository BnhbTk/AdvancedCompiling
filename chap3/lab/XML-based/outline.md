# An XML-based DSL for a simple turtle drawing
As a first support, we may use XML as the base of a simple language to produce Turtle figures. This consists of defining
tags for required actions in the languages. Many designs are possible, especially when it comes to decide to use tags or attributes. As an
example we will a mixture of both of them.

## Language design and predefined tags
Variables can be defined in loop structures. When a variable `var` is declared in a loop, it can be referred to by `@var`.
We propose the following tags:

- `<turtle profile="..."></turtle>`: this is the root element of any program. All elements should be embedded as children. The `profile`
attribute define the output of Turtle: `screen` for a screen rendering (this is the default value), `svg` to produce an svg-image and `eps`
to produce an eps-image.
- `<set color="...">`: set the painting color to a given color. The color is either the name of a color (_blue_, _red_, _yellow_, ...) or the
  the reference to a variable.
- `<forward length="@steps"/>`: draw a line in the forward direction if the pen is not lifted (see below). `length` is the size of the line
  in pixels. It can be an integer or a reference to a variable.
- `<backward length="@steps"/>`: draw a line in the backward direction if the pen is not lifted (see below). `length` is the size of the line
  in pixels. It can be an integer or a reference to a variable.
- `<left angle="@steps"/>`: turns the turtle to the left with `angle`. The angle is an integer or a reference to a variable.
- `<right angle="@steps"/>`: turns the turtle to the right with `angle`. The angle is an integer or a reference to a variable.
- `<lower>...</lower>`: tells Turtle to lower the pen, i.e., every drawing action will produce a line. We can insert any tags inside.
- `<lift>...</lift>`: tells Turtle to lift the pen, i.e., drawing actions will not draw anything, but they will move the turtle.
- `<repeat var="var_name" range="...">...</repeat>`: repeat a sequence of actions many times. Every `repeat` tag defines a new variable that
  will takes values depending on the content of `range`. If the range is an integer (let's say it is $n$), this means that variable will take
  values from 0 up to $n-1$. The range can a list of strings, for instance `range=a|b|c` means that the variable will take values `a`, then `b`
  then `c`. We can embed any sequence of actions inside this tag.

## Example
Let's take this example below. Note that this first XML-directive about using the XSD-schema to specify the authorized grammar of the XML file.
Note that including the XSD schema does not any effect on the XML file itself, but it can be very helpful in an IDE like VS Code. However, as
you will notice the processing that it is possible to check the validity of an XML file against an XSD schema, and hence, we can use this feature
as a compiler.

```xml
<?xml-model href="turl-xml.xsd"?>
<turtle profile="screen">
    <lower>
        <repeat var="steps" range="100">
            <repeat var="cl" range="blue|red|green">
                <set color="@cl"/>
                <forward length="@steps"/>
                <right angle="30"/>
            </repeat>
        </repeat>
    </lower>
</turtle>
```

## Processing steps
In order to execute program written with this DSL, we have to run the following procedures:

1. Load the XSD schema (the grammar of the XML files)
2. Load the XML file then check its validity against the schema (this is equivalent to parsing)
3. Build an AST corresponding to the XML file then make a semantic analysis (about variables)
4. Execute the AST

The AST is an OOP code (that can itself be considered as a DSL here) that can execute the program (follow the lab session ans check the
code on this repo).

## Semantic analysis
Semantic analysis consists of verifying whether variables are declared or not. With each `repeat` command, a new variable is add to the global scope. A new variable may have the same name as an already existing variable (this is not an error). In this case, the new variable will just mask the old one until the current `repeat` command terminates.

For any command trying to use a variable, we look up for this one in the global scope. For instance, the code chunk `<repeat var="a"...>...<repeat var="b"...>...<repeat var="c"...>` defines a scope with including variables `a`, `b` and `c`. If the referenced variable does not exist in the global scope, then a semantic error is raised.
