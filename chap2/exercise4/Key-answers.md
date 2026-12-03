The three code address corresponding to `(x+z)*(y-1)/(8+z)` is the following:
- `u1=x+z`
- `u2=y-1`
- `u3=u1*u2`
- `u4=8+z`
- `u5=u3/u4`

In theory, we would need 5 registers to perform this computation. However, the problem can be solved with much less. In fact, assume
we want to assign variables `u1`, `u2`,... to registers. Let's define the register assigned to variable `ui` by $ref(u_i)$. So, we have the
constraints:
- $reg(u_1)\neq reg(u_2)$ (we cannot assign the register for `u1` and `u2` since both are used in the third instruction)
- $reg(u_3)\neq reg(u_4)$ (we cannot assign the register for `u3` and `u4` since both are used in the fifth instruction)

It is possible to model this problem with a graph in which a node corresponds to a variable. An edge $(reg(u_i),reg(u_j))$ means that we cannot assign the same register to `ui` and `uj`.

```mermaid
graph LR
    u1((u1)):::uncolored --- u2((u2)):::uncolored
    u3((u3)):::uncolored --- u4((u4)):::uncolored
    u5((u5)):::uncolored

    classDef uncolored fill:none,stroke:black
```

This is a classical _graph coloring_ problem that can be solved with the **Welsh&Powell** algorithm.

| Step |  u1  | u2 |  u3  | u4 |  u5  |
| ------------- | ------------- | ------------- | ------------- | ------------- | ------------- |
| Degree  | 1 | 1 | 1 | 1 | 0 |
| Initialization  | N/A | N/A | N/A | N/A | N/A |
| Iteration 1 | B | N/A | B | N/A | B |
| Iteration 2 | B | R | B | R | B |

We get this colored graph:
```mermaid
graph LR
    u1((u1)):::blue --- u2((u2)):::red
    u3((u3)):::blue --- u4((u4)):::red
    u5((u5)):::blue
    classDef blue fill:lightblue,stroke:black
    classDef red fill:pink,stroke:black
```

Naming color _blue_ as register `R1` and the color _red_ as register `R2`, this computation just needs two registers. The new three address code is:
- `R1=x+z`
- `R2=y-1`
- `R1=R1*R2`
- `R2=8+z`
- `R1=R1/R2`
