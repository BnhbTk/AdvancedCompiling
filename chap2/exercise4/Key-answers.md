The three code address corresponding to `(x+z)*(y-1)/(8+z)` is the following $a^2 + b^2 = c^2$:
- `u1=x+z`
- `u2=y-1`
- `u3=u1*u2`
- `u4=8+z`
- `u5=u3/u4`

In theory, we would need 5 registers to perform this computation. However, the problem can be solved with much less. In fact, assume
we want to assign variables $ u_1 $, $u_2$,... to registers. Let's define the register assigned to variable $u_i$: $reg(u_i)$. So we have the
constraints:
- $reg(u_1)!=reg(u_2)$
