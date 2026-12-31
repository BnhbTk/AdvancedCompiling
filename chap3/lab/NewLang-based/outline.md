# An new DSL for a simple turtle drawing
In the second solution, we design a basic new language to support turtle drawing. This solution avoid boilerplate parts in XML like closing
tags, string quotes, etc. However, we will have the parser of the language from scratch.

## Language design
The language uses a close syntax of C language yet some parts are closer to scripting languages.

### Instruction:
The language is kept simple on purpose. Possible instructions are:

- `screen`, `eps`, `svg`: these instructions are places in the beginning of a program to indicate the type of rendering. This command is not
  not mandatory since the default rendering is the screen.
- `color a_color`: defines the color used for next lines. `a_color` is either a variable or name of a string literal color (like "blue").
- `forward length`: draw a line in the forward direction. `length` is how long is the drawn line. It may be an integer or a variable. Drawing
  occurs only if we are in _lower_ mode.
- `backward length`: draw a line in the backward direction. `length` is how long is the drawn line. It may be an integer or a variable. Drawing
  occurs only if we are in _lower_ mode.
- `left angle`: turns the turtle to the left by `angle`. The latter is either an integer or a variable.
- `right angle`: turns the turtle to the right by `angle`. The latter is either an integer or a variable.
- `lower{...}`: activates the lower mode. All drawing commands inside the braces will draw lines.
- `lift{}`: activate the lift mode. All drawing commands inside the braces will not draw lines.
- `for var in range(value){...}`: loops for a value of `var` from 0 to value-1. For each iteration, the internal part is executed. The variable
  `var` will be available. Notice the braces are mandatory.
- `for var in range("a"|"b"|"c"){...}`: this a loop where `var` will take the value `"a"`, `"b"` and `"c"`.

## Example
This code is equivalent to the one presented in the XML-based DSL.

```
screen
lower{
    for steps in range(100){
        for cl in ("blue"|"red"|"green"){
            color cl
            forward steps
            right 30
        }
    }
}
```

## Language grammar
Since we need to write the code of the parser, we will use the grammar below. The tokens are:

| Token | Keyword or example |
| :--- | :--- |
| _SCREEN_ | `screen` |
| _SVG_ | `svg` |
| _EPS_ | `eps` |
| _COLOR_ | `color` |
| _FORWARD_ | `forward` |
| _BACKWARD_ | `backward` |
| _LEFT_ | `left` |
| _RIGHT_ | `right` |
| _REPEAT_ | `for` |
| _IN and RANGE_ | `in` |
| _OR_ | `|` |
| _STR_ | `"blue"` |
| _CSTINT_ | `10` |
| _LP_ | `(` |
| _LB_ | `{` |
| _RP_ | `)` |
| _RB_ | `}` |

The grammar is:

$$
\begin{array}{lcl}
  prog&\rightarrow&output\mbox{ }commands \\
  output&\rightarrow&SCREEN | SVG | EPS | \varepsilon \\
  command&\rightarrow&COLOR\mbox{ }expr \\
  commands&\rightarrow&commands\mbox{ }command | \varepsilon \\
  &|& FORWARD\mbox{ }expr \\
  &|& BACKWARD\mbox{ }expr \\
  &|& LEFT\mbox{ }expr \\
  &|& RIGHT\mbox{ }expr \\
  &|& LOWER\mbox{ }LB\mbox{ }commands\mbox{ }RB \\
  &|& LIFT\mbox{ }LB\mbox{ }commands\mbox{ }RB \\
  &|& FOR\mbox{  }ID\mbox{  }IN\mbox{  }values\mbox{ }LB\mbox{ }commands\mbox{ }RB \\
  expr &\rightarrow& CSTINT | STR | ID \\
  values &\rightarrow& RANGE\mbox{ }LP\mbox{ }expr\mbox{ }RP | LP\mbox{ }strs\mbox{ }RP \\
  strs &\rightarrow& strs\mbox{ }OR\mbox{ }STR | STR \\
\end{array}
$$

The semantic analysis is the same made within the XML-based DSL.
