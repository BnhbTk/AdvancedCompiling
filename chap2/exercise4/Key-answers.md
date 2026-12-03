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
    A[Start] --> B{Condition}
    B -->|Yes| C[Process 1]
    B -->|No| D[Process 2]
```
