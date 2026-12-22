# Three bills, one matrix

Class 12 · Determinants · 4 marks · Competency-based question · teachers' bank

Subject: Mathematics · pattern: situation-application · format: case

## Question

Gautam buys 5 pens, 3 bags and 1 instrument box and pays a sum of ₹ 160. From the same shop, Vikram buys 2 pens, 1 bag and 3 instrument boxes and pays a sum of ₹ 190. Also Ankur buys 1 pen, 2 bags and 4 instrument boxes and pays a sum of ₹ 250.
Based on the above information, answer the following questions :

(i) Convert the given above situation into a matrix equation of the form AX = B.
(ii) Find |A|.
(iii) (a) Find A^{−1}.
OR
(iii) (b) Determine P = A^2 − 5A.

**Hook on the question screen:** Three shop bills, three unknown prices. One matrix equation holds them all.

## Intro (question screen)

> **Teen bills, teen unknown prices.**  
> _Three bills, three unknown prices._

## 1. The three bills

### s01 · Three bills  (8 s)

> **Gautam, Vikram aur Ankur: teeno ke bills dekho.**  
> _Gautam, Vikram and Ankur: look at the three bills._
> **Pen, bag aur box ke prices: x, y, z.**  
> _The prices of a pen, a bag and a box: x, y and z._

**Board**

- *sentence 0* — figure "three"
- *sentence 0* — question card
- *sentence 0.1* — figure shows gau
- *sentence 0.12* — underline "g" in the question
- *sentence 0.3* — figure shows vik
- *sentence 0.32* — underline "v" in the question
- *sentence 0.5* — figure shows ank
- *sentence 0.52* — underline "a" in the question
- *sentence 1.5* — figure shows tx
- *sentence 1.65* — figure shows ty
- *sentence 1.8* — figure shows tz
- *sentence 1.85* — writes "Let the cost of one pen, one bag and one instrument box be ₹ x, ₹ y and ₹ z respectively." (wraps)

## 2. Bills to AX = B

### s02 · Where does it go in A?  (9 s)

> **Teeno bills ek matrix equation banenge: A X equal to B.**  
> _The three bills will make one matrix equation: AX = B._
> **Vikram ke 3 boxes ka 3, matrix A me kahan jayega?**  
> _Vikram's 3 boxes: where does this 3 go in the matrix A?_

**Board**

- *sentence 0* — figure "three"
- *sentence 0.02* — figure shows gau, vik, ank, tx, ty, tz
- *sentence 0.05* — heading "(i)"
- *sentence 0.5* — writes "(to find : A, X and B, with AX = B)"
- *sentence 1.2* — pulses vik
- *on the right answer* — writes "(A : one row a bill; columns x, y, z)"

**Ask (cell):** Vikram bought 3 instrument boxes. Tap the cell of A where this 3 goes

- **When done:**
  > **Bilkul sahi!**  
  > _Exactly right!_
  > **Vikram ki row 2 hai, aur z ka column 3.**  
  > _Vikram’s row is 2, and the column of z is 3._

- **Hint (if idle):**
  > **Pehle Vikram ka bill x, y aur z ki equation me likho.**  
  > _First write Vikram's bill as an equation in x, y and z._


### s03 · The matrix equation  (21 s)

> **Har bill ek equation: Gautam ka 5 x plus 3 y plus z equal to 160.**  
> _Each bill is one equation: Gautam's is 5x + 3y + z = 160._
> **Isi tarah Vikram aur Ankur ke bills: do aur equations.**  
> _In the same way Vikram's and Ankur's bills: two more equations._
> **Matrix form: coefficients ka grid, into column x, y, z, equal to amounts ka column.**  
> _In matrix form: the grid of coefficients, times the column x, y, z, equals the column of amounts._
> **Yaani AX equal to B; A, X, B alag bhi likho.**  
> _That is, AX = B; write A, X and B separately too._

**Board**

- *sentence 0.15* — writes "According to the given information,"
- *sentence 0.3* — pulses gau
- *sentence 0.4* — writes "5x+3y+z = 160"
- *sentence 1.2* — pulses vik
- *sentence 1.3* — writes "2x+y+3z = 190"
- *sentence 1.5* — pulses ank
- *sentence 1.6* — writes "x+2y+4z = 250"  **[½]**
- *sentence 2.1* — writes "In matrix form,"
- *sentence 2.45* — writes "\mat{5,3,1;2,1,3;1,2,4}\mat{x;y;z} = \mat{160;190;250}"  **[½]**
- *sentence 3.15* — writes "that is, AX = B,"
- *sentence 3.5* — writes "where A = \mat{5,3,1;2,1,3;1,2,4},"
- *sentence 3.8* — writes "X = \mat{x;y;z}, B = \mat{160;190;250}"

## 3. The value of |A|

### s04 · Find |A| yourself  (7 s)

> **Ab determinant A: copy me row 1 se expand karo.**  
> _Now |A|: expand it along row 1 in your copy._
> **Poora solve karo: determinant A kitna hai?**  
> _Work it out fully: what is |A|?_

**Board**

- *sentence 0* — figure "expand"
- *sentence 0.05* — heading "(ii)"

**Ask (mcq):** Expand |A| along row 1 on paper, then tap its value (one of 4)

- ❌ **8**
  > **Yahan beech wala term plus ho gaya; row 1 ke signs plus, minus, plus, phir socho.**  
  > _Here the middle term was taken plus; the signs of row 1 are plus, minus, plus; think again._

- ✅ **−22**
  > **Bilkul!**  
  > _Exactly!_
  > **Row 1 ke signs sahi lagaye, isliye minus 22.**  
  > _You put the signs of row 1 correctly, so minus 22._

- ❌ **−28**
  > **Last term ka sign plus hai: plus 1 into uska minor, phir socho.**  
  > _The sign of the last term is plus: plus 1 into its minor; think again._

- ❌ **22**
  > **Har minor opposite order me subtract hua: pehle main diagonal ka product, phir socho.**  
  > _Every minor was subtracted in the opposite order: the main diagonal's product comes first; think again._

- **Hint (if idle):**
  > **5 ki row aur column delete karo: bache chaar numbers uska minor.**  
  > _Delete the row and column of 5: the four numbers left are its minor._


### s05 · The steps in the copy  (15 s)

> **Copy me row 1 se expand karo.**  
> _In the copy, expand along row 1._
> **5 ka minor: 1 into 4 minus 3 into 2.**  
> _The minor of 5: 1 into 4 minus 3 into 2._
> **Baaki do minors bhi isi tarah.**  
> _The other two minors in the same way._
> **To minus 10, minus 15, plus 3: minus 22.**  
> _So minus 10, minus 15, plus 3: minus 22._

**Board**

- *sentence 0.5* — figure shows sg1
- *sentence 0.6* — writes "(expanding along R_1 : signs +, −, +)"
- *sentence 1.15* — figure shows h11, x11
- *sentence 1.3* — writes "|A| = 5\det{1,3;2,4}−3\det{2,3;1,4}+1\det{2,1;1,2}"
- *sentence 2.15* — figure swaps ['h11', 'x11'] → ['h12', 'x12']
- *sentence 1.7* — writes "= 5(1×4−3×2)−3(2×4−3×1)+1(2×2−1×1)" (indent 1)
- *sentence 2.5* — figure swaps ['h12', 'x12'] → ['h13', 'x13']
- *sentence 2.7* — writes "|A| = 5(4−6)−3(8−3)+1(4−1)"  **[½]**
- *sentence 3.2* — writes "= 5(−2)−3(5)+1(3)" (indent 1)
- *sentence 3.5* — writes "= −10−15+3" (indent 1)
- *sentence 3.8* — writes "= −22" (indent 1)  **[½]**

## 4. Nine cofactors

### s06 · Does the inverse exist?  (14 s)

> **Determinant A zero nahi, isliye A inverse exists.**  
> _|A| is not zero, so A inverse exists._
> **Cofactor A i j: minus 1 ki power i plus j, into minor.**  
> _The cofactor A_ij: minus 1 to the power i + j, times the minor._
> **Row 1 ke cofactors: minus 2, minus 5, 3.**  
> _The cofactors of row 1: minus 2, minus 5, 3._

**Board**

- *sentence 0* — figure "minor"
- *sentence 0.05* — heading "(iii) (a)"
- *sentence 0.45* — writes "Since |A| = −22 ≠ 0, A^{−1} exists."  **[½]**
- *sentence 1.05* — writes "Cofactors of the elements of A:"
- *sentence 1.5* — writes "(A_{ij} = (−1)^{i+j} M_{ij}, M_{ij} : minor of a_{ij})"
- *sentence 2.1* — figure shows sr1, h11, x11
- *sentence 2.15* — writes "(A_{11} = +(1×4−3×2) = +(4−6) = −2)"
- *sentence 2.5* — figure swaps ['h11', 'x11'] → ['h12', 'x12']
- *sentence 2.55* — writes "(A_{12} = −(2×4−3×1) = −(8−3) = −5)"
- *sentence 2.8* — figure swaps ['h12', 'x12'] → ['h13', 'x13']
- *sentence 2.85* — writes "(A_{13} = +(2×2−1×1) = +(4−1) = 3)"

### s07 · Row 2 of cofactors  (12 s)

> **A 2 1: 12 minus 2, sign minus, to minus 10.**  
> _A21: 12 minus 2, the sign is minus, so minus 10._
> **A 2 2: 20 minus 1, sign plus, 19.**  
> _A22: 20 minus 1, the sign is plus, 19._
> **Ab A 2 3 copy me nikalo: kitna hai?**  
> _Now work out A23 in your copy: what is it?_

**Board**

- *sentence 0.2* — figure swaps ['h13', 'x13'] → ['h21', 'x21']
- *sentence 0.25* — writes "(A_{21} = −(3×4−1×2) = −(12−2) = −10)"
- *sentence 1.2* — figure swaps ['h21', 'x21'] → ['h22', 'x22']
- *sentence 1.25* — writes "(A_{22} = +(5×4−1×1) = +(20−1) = 19)"
- *sentence 2.1* — figure hides h22, x22
- *on the right answer* — figure shows sr2, h23, x23
- *on the right answer* — writes "(A_{23} = −(5×2−3×1) = −(10−3) = −7)"

**Ask (tiles):** Work out the cofactor A_{23} on paper. Tap its value (one of 3)

- ✅ **−7**
  > **Sahi, sign bhi pakda!**  
  > _Right, and you caught the sign too!_
  > **10 minus 3, 7; sign minus, to minus 7.**  
  > _10 minus 3 is 7; the sign is minus, so minus 7._

- ❌ **7**
  > **Minor 7 sahi hai; ab position 2, 3 ka sign lagao, phir socho.**  
  > _The minor 7 is right; now put the sign of position 2, 3; think again._

- ❌ **−13**
  > **Ye A 3 2 hai; yahan row 2 aur column 3 delete karo, phir socho.**  
  > _This is A32; here delete row 2 and column 3; think again._

- **Hint (if idle):**
  > **Row 2 aur column 3 delete karo; phir sign lagao.**  
  > _Delete row 2 and column 3; then put the sign._


### s08 · Row 3 of cofactors  (12 s)

> **Row 3 ke signs: plus, minus, plus.**  
> _The signs of row 3: plus, minus, plus._
> **Cofactors: 8, minus 13, minus 1.**  
> _The cofactors: 8, minus 13, minus 1._
> **Ab nau cofactors unki position par ek matrix me likho.**  
> _Now write the nine cofactors in their places, as one matrix._

**Board**

- *sentence 0.3* — figure shows sr3
- *sentence 1.1* — figure swaps ['h23', 'x23'] → ['h31', 'x31']
- *sentence 1.15* — writes "(A_{31} = +(3×3−1×1) = +(9−1) = 8)"
- *sentence 1.4* — figure swaps ['h31', 'x31'] → ['h32', 'x32']
- *sentence 1.45* — writes "(A_{32} = −(5×3−1×2) = −(15−2) = −13)"
- *sentence 1.7* — figure swaps ['h32', 'x32'] → ['h33', 'x33']
- *sentence 1.75* — writes "(A_{33} = +(5×1−3×2) = +(5−6) = −1)"
- *sentence 2.5* — writes "Matrix of cofactors = \mat{−2,−5,3;−10,19,−7;8,−13,−1}"  **[½]**

## 5. Cofactors to adj A

### s09 · adj A  (5 s)

> **Ab in nau cofactors se adjoint A banao.**  
> _Now make adj A from these nine cofactors._
> **Uski row 1 kaunsi hai?**  
> _Which is its row 1?_

**Board**

- *sentence 0* — figure "adj"
- *on the right answer* — figure shows hc1, r1
- *on the right answer* — writes "(adj A : transpose of the cofactor matrix)"
- *during the praise 1.3* — figure shows r2, r3
- *during the praise 1.6* — status line "Columns of cofactors → rows of adj A"

**Ask (mcq):** Tap row 1 of adj A (one of 3)

- ❌ **−2, −5, 3**
  > **Ye cofactors ki row 1 hi hai; adjoint me transpose hota hai, phir socho.**  
  > _This is just row 1 of the cofactors; the adjoint takes the transpose; think again._

- ✅ **−2, −10, 8**
  > **Sahi row!**  
  > _The right row!_
  > **Cofactors ka column 1, adjoint A ki row 1 banta hai.**  
  > _Column 1 of the cofactors becomes row 1 of adj A._

- ❌ **−2, 10, 8**
  > **Yahan A 2 1 ka sign nahi laga: cofactor minus 10 hai, phir socho.**  
  > _Here A21 has lost its sign: the cofactor is minus 10; think again._

- **Hint (if idle):**
  > **Adjoint A ki definition yaad karo: cofactors ki matrix se ye kaise banta hai?**  
  > _Recall the definition of adj A: how is it made from the matrix of cofactors?_


## 6. The inverse

### s10 · Divide by |A|  (16 s)

> **To adjoint A ye raha.**  
> _So this is adj A._
> **A inverse equal to 1 by determinant A, into adjoint A.**  
> _A inverse equals 1 by |A|, times adj A._
> **Determinant A minus 22 hai, to aage minus 1 by 22.**  
> _|A| is minus 22, so minus 1 by 22 comes in front._
> **Minus andar le jao: har entry ka sign change, aur yahi answer hai.**  
> _Take the minus inside: every entry changes its sign, and this is the answer._

**Board**

- *sentence 0.3* — writes "adj A = \mat{−2,−10,8;−5,19,−13;3,−7,−1}"  **[½]**
- *sentence 1.3* — writes "∴ A^{−1} = {1/|A|} adj A"
- *sentence 2.2* — writes "(∵ |A| = −22)"
- *sentence 2.5* — writes "= −{1/22} \mat{−2,−10,8;−5,19,−13;3,−7,−1}" (indent 1)
- *sentence 3.25* — writes "(−1 into every entry : each sign changes)"
- *sentence 3.6* — writes "= {1/22} \mat{2,10,−8;5,−19,13;−3,7,1}" (indent 1)  **[½]**

## 7. P = A² − 5A

### s11 · One entry of A²  (14 s)

> **OR wala part: P equal to A square minus 5 A.**  
> _The OR part: P = A^2 − 5A._
> **A square yaani A into A: do matrices ka product.**  
> _A^2 means A times A: the product of two matrices._
> **Copy me nikalo: A square ki row 1, column 1 wali entry kitni hai?**  
> _Work it out in your copy: what is the entry in row 1, column 1 of A^2?_

**Board**

- *sentence 0* — figure "sq"
- *sentence 0.05* — heading "(iii) (b)"
- *sentence 0.5* — writes "(to find : P = A^2 − 5A)"
- *sentence 1.45* — writes "A^2 = \mat{5,3,1;2,1,3;1,2,4}\mat{5,3,1;2,1,3;1,2,4}"
- *on the right answer* — figure shows rw1, cl1
- *on the right answer* — writes "(R_1 × C_1 : 5×5+3×2+1×1 = 25+6+1 = 32)"

**Ask (tiles):** Work out A^2, row 1, column 1, on paper. Tap its value (one of 4)

- ❌ **25**
  > **Ye sirf 5 ka square hai; matrix ka square entry by entry nahi hota, phir socho.**  
  > _This is just 5 squared; a matrix is not squared entry by entry; think again._

- ✅ **32**
  > **Sahi!**  
  > _Right!_
  > **Row 1 into column 1: 25 plus 6 plus 1, yaani 32.**  
  > _Row 1 into column 1: 25 + 6 + 1, that is 32._

- ❌ **35**
  > **Ye row 1 into row 1 ho gaya; doosre A se row nahi lete, phir socho.**  
  > _That is row 1 times row 1; from the second A you do not take a row; think again._

- ❌ **30**
  > **Ye column 1 into column 1 hai; pehle A se column nahi lete, phir socho.**  
  > _That is column 1 times column 1; from the first A you do not take a column; think again._

- **Hint (if idle):**
  > **A into A: pehle A se kya lete ho, aur doosre A se kya?**  
  > _A times A: what do you take from the first A, and what from the second?_


### s12 · A², 5A and P  (16 s)

> **Baaki entries bhi isi tarah: har row into har column.**  
> _The other entries the same way: each row into each column._
> **Inko jodo: ye raha A square.**  
> _Add them up: here is A^2._
> **5 A me A ki har entry 5 se multiply hoti hai.**  
> _In 5A, every entry of A is multiplied by 5._
> **Ab A square se 5 A ki corresponding entries subtract karo.**  
> _Now subtract the corresponding entries of 5A from A^2._
> **Ye raha P, aur yahi answer hai.**  
> _Here is P, and this is the answer._

**Board**

- *sentence 0.45* — writes "= \mat{25+6+1,15+3+2,5+9+4;10+2+3,6+1+6,2+3+12;5+4+4,3+2+8,1+6+16}" (indent 1)  **[½]**
- *sentence 1.45* — writes "= \mat{32,20,18;15,13,17;13,13,23}" (indent 1)  **[½]**
- *sentence 2.4* — writes "5A = \mat{25,15,5;10,5,15;5,10,20}"  **[½]**
- *sentence 3.1* — writes "∴ P = A^2−5A"
- *sentence 3.55* — writes "= \mat{32−25,20−15,18−5;15−10,13−5,17−15;13−5,13−10,23−20}" (indent 1)
- *sentence 4.4* — writes "= \mat{7,5,13;5,8,2;8,3,3}" (indent 1)  **[½]**

## End

> **Yaad rakho: adjoint A me cofactors ke columns, rows bante hain.**  
> _Remember: in adj A the columns of cofactors become rows._
> **Aur determinant A ka sign har entry tak jaata hai.**  
> _And the sign of |A| reaches every entry._

**Remember:** adj A: columns of cofactors become rows · {1/|A|}: the sign of |A| reaches every entry

## Word cards

- **instrument box** — A geometry box: compass, divider, set squares and protractor. _One of the three items on every bill._
- **respectively** — In the same order. _The three letters follow the order of the three items in the question._
- **coefficient** — The number that multiplies an unknown. _“1 bag” has coefficient 1, so the equation shows just y._
- **minor** — The determinant obtained by deleting the row and the column in which the element lies. _For the element 5, the numbers 1, 3, 2, 4 are left._
- **cofactor** — The minor with the sign of its place: plus or minus. _Along the first row the signs go plus, minus, plus._
- **adjoint (adj A)** — The transpose of the matrix of cofactors: its rows are written as columns. _It is the grid that 1 by |A| multiplies to give the inverse._
- **non-singular** — A square matrix whose determinant is not zero. _Only such a matrix has an inverse; that is why the “Since …” line is written._

_Total voice: 5.0 minutes in 39 clips._
