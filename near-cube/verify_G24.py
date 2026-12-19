"""Checks identities and small stress cases only. No asymptotic theorem is certified here."""
import sympy as s
from fractions import Fraction as F
from itertools import product, combinations
a,b,c,d,e,f,u,v=s.symbols('a b c d e f u v')
L=a*u*u+b*u*v+c*v*v+d*u+e*v+f
D=b*b-4*a*c
P=2*a*u+b*v+d
B=4*a*e-2*b*d
C=4*a*f-d*d
assert s.expand((2*D*v-B)**2-4*D*P**2-(B**2+4*D*C)+16*a*D*L)==0
assert F(1,3)+F(2,3)*F(1,7)==F(3,7)==(1-F(1,7))/2
assert F(3,2)+F(3,7)*F(3,8)==F(93,56)
assert F(5,3)+F(3,7)*F(31,72)==F(311,168)
# Parabolic slices of the nonsplit level h=-1: k=1, n=45j^2+1.
for l in range(1,12):
 pts=[(1,j,45*j*j+1) for j in range(-l,l+1)]
 def det(t):
  (_,x,A),(_,y,B),(_,z,C)=t
  return (y-x)*(C-A)-(z-x)*(B-A)
 assert max(map(det,combinations(pts,3)))==90*l**3
# Isotropic plane: h=45, infinitely many points on the affine line.
for k in range(1,70):
 j=2*k+1;n=180*k+180
 assert 45*j*j-k*n==45
print("G24 symbolic identity, exponents, parabola and excluded line passed")
