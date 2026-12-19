"""Local algebra checks only, not a formal proof of G20."""
import sympy as s
h,m,U,V,j,k,n,a,t=s.symbols('h m U V j k n a t')
D=m*m-4*h*h
g=s.det(s.Matrix([[2*h,m,U],[m,2*h,V],[U,V,2*h]]))
assert s.expand((2*h*V-m*U)**2-D*(U**2-4*h**2)+2*h*g)==0
z=n-90*a*j+45*a*a*k
assert s.expand(45*(j-a*k)**2-k*z-(45*j*j-k*n))==0
assert s.Matrix([k,j-a*k,z+h*k/t**2]).jacobian([k,j,n]).det()==1
assert s.expand(45*j**2-k*(90*a*j-45*a*a*k)-45*(j-a*k)**2)==0
Q=s.Rational
for T,target in [(-Q(1,8),Q(27,40)),(-Q(1,2),Q(3,5))]:
 R=Q(1,5)
 f=max(0,T+R,5*R-1)
 assert f+3*R==target
 assert f+3*R/2+max(0,Q(1,3)+T-7*R/6,-Q(2,3)+17*R/6)<target
print('G20 algebra and exponents passed')
