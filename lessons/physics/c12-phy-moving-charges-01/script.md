# Field on the axis of a loop

Class 12 · Moving Charges and Magnetism · 5 marks · Competency-based question · teachers' bank

Subject: Physics · pattern: standard-derivation-or-proof · format: derivation

## Question

(a) Using the Biot–Savart law, derive the magnetic field at a point on the axis of a circular loop of radius R carrying current I, at a distance x from its centre. (3)
(b) A coil of 100 turns and radius 10 cm carries 2 A. Find the field at its centre, and the distance along the axis at which the field falls to one-eighth of this value. (2)


**Hook on the question screen:** Every element of the loop gives a tilted field at P. What is left when the whole loop is added?

## Intro (question screen)

> **Har element ka field P par tilted hai.**  
> _Every element gives a tilted field at P._
> **Poore loop ka net field kis taraf hoga?**  
> _Which way will the net field of the whole loop point?_

## 1. (a) Which component cancels?

### s01 · dB at P  (8 s)

> **Top element ka field dB, r ke perpendicular hai.**  
> _The field dB of the top element is perpendicular to r._
> **dB ke do components hain: axis ke along, aur perpendicular.**  
> _dB has two components: along the axis, and perpendicular to it._

**Board**

- *sentence 0* — figure "loop-axis"
- *sentence 0* — figure shows loop, I, axis, P
- *sentence 0.2* — figure shows dl
- *sentence 0.45* — figure shows r
- *sentence 0.6* — figure shows dB, ra_P
- *sentence 0.85* — status line "dB is perpendicular to r"
- *sentence 1.45* — figure shows dBx
- *sentence 1.8* — figure shows dBp, proj

### s02 · Predict  (5 s)

> **Opposite element dl-prime ka field socho: kaunsa component cancel hoga?**  
> _Think of the field of the opposite element dl′: which component will cancel?_

**Board**

- *sentence 0.1* — figure shows dl2, r2
- *on the right answer* — figure shows dB2, dB2p
- *during the praise 1.5* — figure swaps ['dBp', 'dB2p'] → ['cancel']
- *during the praise 1.85* — figure swaps ['dBx'] → ['sum']
- *during the praise 1.9* — status line "⊥ components cancel in pairs · axial ones add"

**Ask (pick):** With dl′ too, which part of dB cancels? Tap it on the figure.

- ❌ **dBₓ**
  > **dB-prime ka axial part bhi forward hai.**  
  > _The axial part of dB′ also points forward._
  > **Ye parts add honge, phir socho.**  
  > _These parts add up; think again._

- ✅ **dB⊥**
  > **Sahi pakda!**  
  > _Well caught!_
  > **dB-prime ka perpendicular part neeche hai: equal and opposite, to cancel.**  
  > _The perpendicular part of dB′ points down: equal and opposite, so they cancel._

- ❌ **the whole dB**
  > **dB-prime, dB ki line par nahi hai.**  
  > _dB′ does not lie along the line of dB._
  > **Poora cancel nahi hoga, phir socho.**  
  > _The whole of it will not cancel; think again._

- **Hint (if idle):**
  > **dB-prime bhi apne r ke perpendicular hai: use resolve karo.**  
  > _dB′ too is perpendicular to its own r: resolve it._


## 2. (a) Field of one element

### s03 · Biot–Savart law for dl  (17 s)

> **Ab ise exam copy me likho: pehle ek element ka field.**  
> _Now write it in the exam copy: first, the field of one element._
> **Biot–Savart law lagao: angle 90 degree hai, kyunki dl, r ke perpendicular hai.**  
> _Apply the Biot–Savart law: the angle is 90°, because dl is perpendicular to r._
> **O par right angle hai: small r square, x square plus capital R square.**  
> _There is a right angle at O, so r² = x² + R²._
> **Ise law me rakho: pehla half mark yahin hai.**  
> _Put it into the law: the first half mark is here._

**Board**

- *sentence 0* — figure "loop-axis"
- *sentence 0.5* — pulses dl
- *sentence 0.6* — point  **Field of one element** · By the Biot–Savart law, the element dl at the top of the loop gives at P
- *sentence 1.2* — writes "dB = {μ_{0}/4π} · {I dl sin 90°/r^2}"
- *sentence 1.6* — status line "dl ⊥ r, so sin 90° = 1"
- *sentence 2.05* — figure shows O, R, xdim
- *sentence 2.2* — figure shows ra_O, tri
- *sentence 2.5* — writes "r^2 = x^2 + R^2"
- *sentence 3.3* — writes "dB = {μ_{0}/4π} · {I dl/x^2 + R^2}"  **[½]**
- *sentence 3.8* — writes "(dl is perpendicular to r for every element of the loop.)" (wraps)

## 3. (a) Resolve and add

### s04 · Resolve dB  (16 s)

> **Ab wahi cancel wali baat likho: ye sentence poore ek mark ka hai.**  
> _Now write that cancelling in words: this sentence carries one full mark._
> **To sirf axial components add honge: har element ka dB cos theta.**  
> _So only the axial components add: dB cos θ of every element._
> **Figure me do right angles hain: dB aur r, axis aur radius.**  
> _The figure has two right angles: dB with r, and the axis with the radius._
> **To cos theta kya hoga?**  
> _So what is cos θ?_

**Board**

- *sentence 0* — figure "loop-axis"
- *sentence 0.3* — point  **Resolve dB** · dB has a component dB_x = dB cos θ along the axis and dB_{⊥} = dB sin θ perpendicular to it. For diametrically opposite elements the perpendicular components are **equal and opposite**, so they **cancel**.  **[1]**
- *sentence 0.6* — pulses cancel
- *sentence 1.4* — writes "Add the axial components: from the figure,"
- *sentence 1.6* — pulses sum
- *sentence 1.85* — figure shows th
- *sentence 2.5* — pulses ra_P
- *sentence 2.8* — pulses ra_O
- *on the right answer* — figure shows th2
- *during the praise 1.4* — writes "cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}}"

**Ask (tiles):** θ is between dB and the axis. Tap the ratio equal to cos θ.

- ❌ **{x/r}**
  > **Figure me x by r, r aur axis ka cos hai.**  
  > _In the figure, x/r is the cos of the angle between r and the axis._
  > **Theta wo nahi, phir socho.**  
  > _That is not θ; think again._

- ✅ **{R/r}**
  > **Exactly!**  
  > _Exactly!_
  > **Yahi theta element par bhi hai, radius aur r ke beech.**  
  > _The same θ also sits at the element, between the radius and r._

- ❌ **{R/x}**
  > **Triangle me radius aur x right angle ke sides hain.**  
  > _In the triangle, the radius and x are the sides of the right angle._
  > **cos me hypotenuse chahiye, phir socho.**  
  > _A cos needs the hypotenuse; think again._

- **Hint (if idle):**
  > **Theta ko triangle me dhundho: element par, radius aur r ke beech.**  
  > _Find θ in the triangle: at the element, between the radius and r._


### s05 · Add round the loop  (21 s)

> **Ab poore loop par add karo: B equal to closed integral dB cos theta.**  
> _Now add round the whole loop: B = ∮dB cos θ._
> **mu naught, I, radius aur r har element ke liye same hain.**  
> _μ₀, I, the radius and r are the same for every element._
> **Andar bacha closed integral dl: loop ki length, 2 pi R.**  
> _Inside, only ∮dl is left: the length of the loop, 2πR._
> **Simplify karo: neeche 2 bacha, aur upar capital R square.**  
> _Simplify: 2 is left below, and R² on top._
> **Direction right-hand thumb rule se: field axis ke along hai.**  
> _The direction comes from the right-hand thumb rule: the field is along the axis._

**Board**

- *sentence 0.3* — pulses loop
- *sentence 0.55* — writes "B = ∮dB cos θ"
- *sentence 1.5* — writes "= {μ_{0}I/4π(x^2 + R^2)} · {R/(x^2 + R^2)^{1/2}} ∮dl" (indent 1)  **[½]**
- *sentence 2.35* — writes "Use ∮dl = 2πR:"
- *sentence 2.75* — writes "B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR"  **[½]**
- *sentence 3.5* — writes "B = {μ_{0}IR^{2}/2(x^2 + R^2)^{3/2}}"  **[½]**
- *sentence 4.3* — figure swaps ['dB', 'dBx', 'dB2', 'cancel', 'sum', 'proj', 'th', 'ra_P'] → ['Bax']
- *sentence 4.6* — writes "The field is along the axis, in the direction given by the right-hand thumb rule." (wraps)

## 4. (b) Field at the centre

### s06 · Given, and B₀  (10 s)

> **Part (b): coil me 100 turns, radius 0.1 metre, current 2 ampere.**  
> _Part (b): a coil of 100 turns, radius 0.1 metre, current 2 ampere._
> **Coil ke centre par field B naught kitna hai?**  
> _What is the field B₀ at the centre of the coil?_

**Board**

- *sentence 0.35* — Given: N = 100; R = 10 cm = 0.1 m; I = 2 A | Asked: field at the centre, B_0; x where B = {B_0/8}

**Ask (mcq):** The field at the centre of the coil, B_0, is about…

- ❌ **1.26 × 10^{−5} T**
  > **Ye ek turn ka field hai.**  
  > _This is the field of one turn._
  > **Given me N dekho, phir socho.**  
  > _Look at N in the Given; think again._

- ❌ **4.0 × 10^{−4} T**
  > **Ye long straight wire ka formula hai.**  
  > _This is the formula of a long straight wire._
  > **Result (a) me x zero rakho, phir socho.**  
  > _Put x = 0 in result (a); think again._

- ✅ **1.26 × 10^{−3} T**
  > **Badhiya!**  
  > _Nice!_
  > **x zero rakha, aur turns ke liye N se multiply kiya.**  
  > _You put x = 0, and multiplied by N for the turns._

- ❌ **2.5 × 10^{−3} T**
  > **Result (a) ke denominator me 2 bhi hai.**  
  > _The denominator of result (a) also has a 2._
  > **Use rakh kar dobara nikaalo, phir socho.**  
  > _Keep it and work it out again; think again._

- **Hint (if idle):**
  > **Result (a) me x zero rakho, phir turns socho.**  
  > _Put x = 0 in result (a), then think of the turns._


### s07 · The value of B₀  (23 s)

> **Centre par x zero hai, aur N turns: B naught, mu naught N I by 2R.**  
> _At the centre x is zero, and there are N turns: B₀ = μ₀NI/2R._
> **Values rakho: 100 into 2 by 2 into 0.1, yaani 1000.**  
> _Put in the values: 100 × 2 over 2 × 0.1, that is 1000._
> **To B naught 4 pi into 10 ki power minus 4 tesla.**  
> _So B₀ is 4π × 10^−4 tesla._
> **4 pi about 12.56 hai: B naught 1.26 into 10 ki power minus 3 tesla.**  
> _4π is about 12.56: B₀ is about 1.26 × 10^−3 tesla._
> **Graph par B naught ka one-eighth yahan hai.**  
> _On the graph, one-eighth of B₀ is here._

**Board**

- *sentence 0* — figure "field-graph"
- *sentence 0* — figure shows coil, axes
- *sentence 0.15* — figure shows curve
- *sentence 0.3* — writes "Field at the centre (x = 0), N turns:"
- *sentence 0.45* — figure shows b0
- *sentence 0.65* — writes "B_0 = {μ_{0}NI/2R}"
- *sentence 1.2* — writes "= {4π × 10^{−7} × 100 × 2/2 × 0.1}" (indent 1)  **[½]**
- *sentence 1.85* — writes "= 4π × 10^{−7} × 1000" (indent 1)
- *sentence 2.4* — writes "= 4π × 10^{−4} T" (indent 1)
- *sentence 2.7* — pulses b0
- *sentence 3.25* — status line "4π ≈ 12.56"
- *sentence 3.6* — writes "B_0 ≈ 1.26 × 10^{−3} T"  **[½]**
- *sentence 4.45* — figure shows eighth

## 5. (b) Where B is one-eighth

### s08 · Find x  (9 s)

> **B by B naught lo: mu naught, N aur I cancel.**  
> _Take B over B₀: μ₀, N and I cancel._
> **R 10 centimetre hai: to x, axis ke along, kitna hai?**  
> _R is 10 centimetres: so what is x, along the axis?_

**Board**

- *sentence 0* — figure "loop-axis"
- *sentence 0.05* — figure swaps ['Bax', 'th2', 'dl2', 'r2', 'dB', 'dBx', 'dBp', 'dB2', 'dB2p', 'cancel', 'sum', 'proj', 'th', 'ra_P'] → ['loop', 'I', 'axis', 'P', 'dl', 'r', 'O', 'R', 'xdim', 'ra_O', 'tri']
- *sentence 0.2* — writes "Point where B falls to {B_0/8}:"
- *sentence 0.6* — writes "{B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8}"
- *sentence 1.5* — pulses xdim

**Ask (tiles):** The distance along the axis, x, comes to…

- ❌ **20 cm**
  > **Ratio me neeche x square plus R square hai, akela x nahi, phir socho.**  
  > _Below, the ratio has x² + R², not x alone; think again._

- ✅ **17.3 cm**
  > **Perfect!**  
  > _Perfect!_
  > **Cube root se 2R aaya, jo small r hai.**  
  > _The cube root gave 2R, which is r._

- ❌ **26.5 cm**
  > **Board par power dekho: 3 by 2 hai.**  
  > _Look at the power on the board: it is 3/2._
  > **8 ka cube root lo, phir socho.**  
  > _Take the cube root of 8; think again._

- **Hint (if idle):**
  > **Pehle dono sides ka cube root lo.**  
  > _First take the cube root of both sides._


### s09 · The working, and the answer  (21 s)

> **Dono sides ka cube root lo: right side 1 by 2 bana.**  
> _Take the cube root of both sides: the right side becomes 1/2._
> **Cross-multiply karo: ye root wala term 2R ke equal hai.**  
> _Cross-multiply: this root term equals 2R._
> **Ye 2R small r hai, x nahi: dono sides square karo.**  
> _This 2R is r, not x: square both sides._
> **To x square 3 R square, aur x root 3 R.**  
> _So x² = 3R², and x = √3 R._
> **Root 3, 1.732 hai: into 10, to x about 17.3 centimetre.**  
> _√3 is 1.732: times 10, so x is about 17.3 centimetres._

**Board**

- *sentence 0.55* — writes "{R/(x^2 + R^2)^{1/2}} = {1/2}"
- *sentence 1.5* — writes "(x^2 + R^2)^{1/2} = 2R"
- *sentence 2.2* — figure shows lab_r
- *sentence 2.3* — writes "2R is r (dl to P), not x"
- *sentence 2.75* — writes "x^2 + R^2 = 4R^2"  **[½]**
- *sentence 3.3* — writes "x^2 = 3R^2 ⇒ x = √{3} R"
- *sentence 4.3* — writes "= 1.732 × 10 cm" (indent 1)
- *sentence 4.6* — figure shows lab_x
- *sentence 4.7* — writes "x ≈ 17.3 cm"  **[½]**

## End

> **Yaad rakho: 2R par mat rukna, wo small r hai; x root 3 R hai.**  
> _Remember: do not stop at 2R, that is r; x is √3 R._
> **Aur cancel wali line zaroor likhna.**  
> _And always write the line about cancelling._

**Remember:** (x^2 + R^2)^{1/2} = 2R is r: x = √{3} R · Write it: ⊥ components cancel in pairs

## Word cards

- **current element (I dl)** — A very small piece of the wire, of length dl, carrying the current I. _Here dl is the piece at the top of the loop._
- **axis of the loop** — The straight line through the centre of the loop, perpendicular to its plane. _P lies on this line, at a distance x from O._
- **component (to resolve)** — The part of a vector along a chosen direction; to resolve is to split a vector into two such parts. _dB is split into a part along the axis and a part perpendicular to it._
- **diametrically opposite** — At the two ends of one diameter of the loop. _The top and bottom elements of the loop._
- **∮ (closed-loop integral)** — Add up over the whole loop, once round. _∮dl is the full length of the wire._
- **μ_{0} (permeability of free space)** — A constant of nature: 4π × 10^{−7} T m A^{−1}. _It appears in the Biot–Savart law._
- **right-hand thumb rule** — Curl the fingers of the right hand the way the current goes round; the thumb shows the field. _It gives the direction of B on the axis._
- **turns (N)** — How many times the wire goes round. _The coil in part (b) has 100 turns._
- **tesla (T)** — The SI unit of magnetic field. _B₀ is written in tesla._

_Total voice: 4.0 minutes in 29 clips._
