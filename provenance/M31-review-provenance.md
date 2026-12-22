# M31  /  Review of test descriptions

## Record of the language review

### Reason for the interruption

*Cited / Rule B4, page 2. Activity history, check_prose and ledger_audit, 22 December 2026.*

I copied terse descriptions of six test procedures into a draft table. The independent language reviewer check_prose and the separate evidence reviewer ledger_audit both requested a stop. I suspended scientific work. The Git object name of the reviewed Markdown text was afd9243723cb2c880670273be068102226823119. The reviewers identified the following problems in that version. The creation event and separate reply for each reviewer establish the scope of its participation. A third reviewer, review_record, checked this record against the ledger.

### Products of quaternions

*Computed / C-Q03 and C-Q07, Python f7be3cd and Wolfram Language 2423d8e. Draft lines 51 and 55.*

My wording could suggest that conjugation reduces a norm. Write $q=(q_0,q_1,q_2,q_3)$ for a quaternion and $\bar q=(q_0,-q_1,-q_2,-q_3)$ for its quaternion conjugate. The product $q\bar q$ is the scalar $\sum_{j=0}^3q_j^2$ times the identity. My description of the product of two purely imaginary quaternions also left a sign unclear. For three-dimensional real vectors $a,b$, the scalar part of $(0,a)(0,b)$ is $-a\cdot b$ and the vector part is $a\times b$.

### Sign reversal

*Computed / C-Q09 and C-M06, Python f7be3cd and Wolfram Language 2423d8e. Draft lines 57 and 175.*

The table left the operation implicit. For the tested matrices $A$, changing $A$ to $-A$ preserves the transformation $X\mapsto AXA^\dagger$ of a Hermitian two by two matrix $X$ representing a point of Minkowski space. The dagger denotes the conjugate transpose.

### Two different bracket calculations

*Computed / C-S03 and C-S06, Python f7be3cd and Wolfram Language 2423d8e. Draft lines 139 and 142.*

Write an octonion as a pair of quaternions. Use $(a,b)(c,d)=(ac-\bar d b,da+b\bar c)$ with quaternion conjugation denoted by a bar. For the quaternion basis $q_0=1,q_1,q_2,q_3$, let $q_1q_2=q_3$ in cyclic order and $q_j^2=-1$ for $1\le j\le3$. Put $e_{4+j}=(0,q_j)$ for $0\le j\le3$. With commutator $[x,y]=xy-yx$ and imaginary quaternion $u$, the mixed bracket is $[(u,0),(0,b)]=(0,2bu)$. The Jacobiator is the cyclic sum of $[[x,y],z]$. At $(e_4,e_5,e_6)$ it is $-12e_7$.
