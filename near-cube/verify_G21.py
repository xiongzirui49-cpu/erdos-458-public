import sympy as s
x,k,j,n,a,u,z,t,t0,m,p=s.symbols('x k j n a u z t t0 m p', nonzero=True)
f=81*((1+x)**s.Rational(5,3)-1)-135*x
assert s.series(45*x*x-f-5*(f/(45*x))**3,x,0,6).removeO()==x**5/27
assert s.simplify(s.det(s.Matrix([k,n/(45*a)-j,n-90*a*j+45*a*a*k]).jacobian([k,j,n])))==1
assert s.expand(t*t-2*t*t0+t0*t0-(t-t0)**2)==0
assert s.expand((45*(m*k+p)**2-k*(45*m*m*k+90*m*p))-45*p*p)==0
assert s.expand((45*m*m*k+90*m*p)/(45*a)-(m*k+p)-(m*(m-a)*k+(2*m-a)*p)/a)==0
Q=s.Rational
for theta,T,ex in [(Q(1,2),-Q(1,8),Q(15,8)),(Q(7,12),-Q(1,2),Q(23,12))]:
 w=max(0,T+theta,2*theta-1)
 assert w+3*theta==ex
 assert w+3*theta/2+max(0,Q(1,3)+T-7*theta/6,-Q(8,3)+23*theta/6)<ex
print('Taylor, determinant, tangent and exponent checks passed')
