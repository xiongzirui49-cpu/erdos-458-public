from math import gcd
from fractions import Fraction as Q
import sympy as s
j,k,b,r,a,z=s.symbols('j k b r a z')
n=81*(b-k**5)-135*k*k*j
h=45*j*j-k*n
X=s.Matrix([r*r*k,r*j,n])
L=s.Matrix([[1,0,0],[-a,1,0],[45*a*a,-90*a,1]])
assert L.det()==1
assert s.expand(k*(L*X)[2]-45*(j-a*r*k)**2+h)==0
assert s.expand((L*X)[1]-r*(j-a*r*k))==0
assert s.binomial(s.Rational(5,3),3)==-s.Rational(5,81)
assert 4*Q(1,32)==Q(1,8) and 4*Q(1,8)==Q(1,2)
assert 8*Q(1,8)==1
count=0
for u in range(2,60):
 for v in range(-80,81):
  if gcd(u,v)>1:continue
  w=45*v*v-u*(81*(13-u**5)-135*u*u*v)
  assert gcd(w,u)==gcd(45,u)
  if not w:continue
  R=1
  for p,e in s.factorint(abs(w)).items():R*=p**(e//3)
  D=w//R**3
  for p in s.factorint(u):
   if 30%p:
    assert s.legendre_symbol(5*D*R,p)==1
    count+=1
print('G19 identities and boundary checks passed. Local symbol tests:',count)
