bank=defaultdict(lambda:([],[]));group=''
def put(m,P,F):
 p,f=bank[k,group,m];j=len(p);p.extend(P);f.extend(tuple(j+i for i in t) for t in F)
cube=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(m,p,w,d,h,u=X):
 a=u*(w/2);b=Z.cross(u)*(d/2);c=Z*(h/2);p=V(p)
 put(m,[p-a-b-c,p+a-b-c,p+a+b-c,p-a+b-c,p-a-b+c,p+a-b+c,p+a+b+c,p-a+b+c],cube)
def B(m,x,y,z,w,d,h):box(m,(x,y,z+h/2),w,d,h)
def loft(m,L,n=10):
 put(m,[p for l in L for p in l],[tuple(reversed(range(n))),tuple(range(n*(len(L)-1),n*len(L)))]+[(j+i,j+(i+1)%n,j+(i+1)%n+n,j+i+n) for j in range(0,(len(L)-1)*n,n) for i in range(n)])
def rod(m,p,q,r,t=None,n=10):
 p=V(p);q=V(q);a=(q-p).normalized();b=a.orthogonal().normalized();c=a.cross(b)
 D=[b*cos(i*tau/n)+c*sin(i*tau/n) for i in range(n)]
 loft(m,[[p+h*r for h in D],[q+h*(t if t!=None else r) for h in D]],n)
def ball(m,p,a,b,c,n=10):
 loft(m,[[V(p)+V((a*cos(i*tau/n)*cos(t),b*sin(i*tau/n)*cos(t),c*sin(t))) for i in range(n)] for t in [-1.48,-1,-.5,0,.5,1,1.48]],n)
def P(x,y,d):return V(((x-600)*d/2000,d,1.63+(688-y)*d/2000))
def facet(o,u):
 n=u.cross(Z)
 return lambda x,z,y=0:o+u*x+Z*z+n*y
def faces(p,u,a,b):
 d=Z.cross(u);return [(facet(p,u),u,a),(facet(p+d*b,-d),-d,b)]
palms=[(100,292,72,45,.19),(-90,102,86,46,.17),(945,935,381,47,.115),(1058,1046,438,44,.125),(1172,1196,333,53,.12),(960,979,452,54,.118),(1228,1150,506,50,.10),(389,408,587,44,.105),(78,78,500,56,.105)]
poles=[(-3.15,33.1,9.84),(4.98,33.8,9.67)]
trees=[(580,521,61,2.2),(660,530,67,2.4),(809,462,62,2.2),(875,454,79,2.9),(746,556,54,1.7),(244,540,64,2.2),(169,578,65,1.8),(1110,565,88,3.6)]
def driver(x,y,a):
 u=V((cos(a),sin(a),0));return facet(V((x,y,0)),u),u
def leaf(p,q,d,t,m,w):
 a=t*w
 put(m,[p,q-a,q+a,d],[(0,2,1),(1,2,3)])
def frond(p,angle,L,drop,up,n=40):
 u=V((cos(angle),sin(angle),0));t=Z.cross(u);c=U(-.21,.21)
 def at(a):return p+L*(a*u+Z*(up*a-drop*a*a)+t*(c*a*a))
 for j in range(9):rod('rib',at(j/9),at((j+1)/9),L*.011*(1-j/11),L*.011*(1-(j+1)/11),5)
 for i in range(n):
  for h in [-1,1]:
   a=.1+.89*(i+U(0,.9))/n;q=at(a);l=L*U(.16,.27)*sin(a*pi)**.5
   b=at(min(1,a+.095))-q
   mid=q+b*.57+l*(t*h*.54+Z*U(-.42,.18))
   end=q+b*1.4+l*(t*h*U(.59,1)+Z*U(-1.26,-.46))
   leaf(q,mid,end,(u+Z*(up-drop*2*a)).normalized(),pick(['fern','leaf','leaf','frond','frond2']),L*U(.009,.021))
