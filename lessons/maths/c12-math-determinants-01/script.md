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

**Hook on the question screen:** Three shop bills, three unknown prices. Guess what one box costs, then let one matrix check your guess.

## Intro (question screen)

> **Ye question long dikhta hai, par ek bhi equation solve nahi karni.**  
> _This question looks long, but not a single equation has to be solved._

## 1. The three bills

### s01 · The shop

> **Ek stationery shop, teen customers: Gautam, Vikram aur Ankur.**  
> _One stationery shop, three customers: Gautam, Vikram and Ankur._
> **Teeno pens, bags aur instrument boxes lete hain, aur bill pe sirf total aata hai.**  
> _All three buy pens, bags and instrument boxes, and the bill shows only the total._
> **Ek cheez ka price kisi ko nahi pata: pehle AX equal to B banao, phir determinant A, aur teesre part me A inverse.**  
> _Nobody knows the price of one item: first AX = B, then |A|, and in part three A inverse._

**Board**

- *sentence 0* — figure "shop"
- *sentence 0* — question card
- *sentence 0.1* — figure shows shop
- *sentence 0.45* — figure shows gau
- *sentence 0.5* — underline "g" in the question
- *sentence 0.65* — figure shows vik
- *sentence 0.7* — underline "v" in the question
- *sentence 0.85* — figure shows ank
- *sentence 0.9* — underline "a" in the question
- *sentence 1.3* — figure shows items
- *sentence 1.8* — figure shows tot
- *sentence 2.15* — figure shows tags
- *sentence 2.45* — highlight "p1" in the question
- *sentence 2.7* — highlight "p2" in the question
- *sentence 2.9* — highlight "p3" in the question

### s02 · Guess one price

> **Pehle ek guess lagao: Ankur ne 4 instrument boxes liye, aur poora bill sirf ₹ 250 aaya.**  
> _First, a guess: Ankur took 4 instrument boxes, and his whole bill was only ₹ 250._
> **To ek instrument box kitne ka hoga?**  
> _So what does one instrument box cost?_

**Board**

- *sentence 0.3* — pulses ank
- *sentence 0.75* — pulses ibox
- *during the praise 1.2* — figure swaps ['tags'] → ['tx', 'ty', 'tz']
- *during the praise 1.55* — writes "Let the cost of one pen, one bag and one instrument box be ₹ x, ₹ y and ₹ z respectively." (wraps)

**Ask (estimate):** Guess: what does one instrument box cost?

Number line 0–100 rupees, answer **50** (close = within 10)

- **If the guess was far off:**
  > **Ankur ke 4 boxes hi ₹ 250 se kam me aa gaye, to ek box kitne tak ho sakta hai, socho.**  
  > _Ankur's 4 boxes alone came to less than ₹ 250, so think how much one box can cost at most._
  > **Ab copy ki first line Let se: pen x, bag y aur box z, respectively, yaani question wale order me.**  
  > _Now the first line of the copy, Let: pen x, bag y and box z, respectively, that is, in the question's order._

- **When done:**
  > **Bahut paas, box ₹ 50 ka hai, aur end me matrix khud ye check karega.**  
  > _Very close, the box costs ₹ 50, and at the end the matrix itself will check it._
  > **Ab copy ki first line Let se: pen x, bag y aur box z, respectively, yaani question wale order me.**  
  > _Now the first line of the copy, Let: pen x, bag y and box z, respectively, that is, in the question's order._


## 2. Bills to AX = B

### s03 · One row of A

> **Part one: teeno bills ko ek ke neeche ek rakho, to numbers ka grid ban jaata hai.**  
> _Part (i): put the three bills one under the other, and the numbers form a grid._
> **A me sirf wo numbers aate hain jo x, y, z ko multiply karte hain; to A ki row 1 kaunsi hai?**  
> _A holds only the numbers that multiply x, y and z; so which is row 1 of A?_

**Board**

- *sentence 0* — figure "bills"
- *sentence 0.05* — heading "(i)"
- *sentence 0.3* — figure shows head
- *sentence 0.5* — figure shows r1
- *sentence 0.65* — figure shows r2
- *sentence 0.8* — figure shows r3
- *sentence 1.05* — writes "According to the given information,"
- *sentence 1.4* — figure shows xl
- *during the praise 0.5* — figure shows h1
- *during the praise 1.35* — writes "5x+3y+z = 160"

**Ask (mcq):** Which three numbers make row 1 of A?

- ❌ **5, 2, 1**
  > **Ye teeno buyers ke pens hain, yaani sirf x ke saath wale numbers.**  
  > _These are the pens of all three buyers, that is, only the numbers that go with x._
  > **Row 1 into column x, y, z se kisi ek buyer ka poora bill banna chahiye, phir socho.**  
  > _Row 1 times the column x, y, z must give one buyer's whole bill; think again._

- ✅ **5, 3, 1**
  > **Sahi row pakdi!**  
  > _You caught the right row!_
  > **Gautam ka bill ek equation hai, 5x plus 3y plus z equal to 160, aur ek equation matlab A ki ek row.**  
  > _Gautam's bill is one equation, 5x + 3y + z = 160, and one equation means one row of A._

- ❌ **160, 190, 250**
  > **Ye to paid amounts hain, inke saath x, y ya z multiply nahi hota.**  
  > _These are the amounts paid; x, y or z does not multiply them._
  > **A me sirf x, y, z ko multiply karne wale numbers aate hain, phir socho.**  
  > _A holds only the numbers that multiply x, y and z; think again._

- **Hint (if idle):**
  > **Row 1 ko column x, y, z se multiply karke dekho, kaunsi equation banti hai.**  
  > _Multiply row 1 by the column x, y, z and see which equation it makes._


### s04 · The matrix equation

> **To har bill ek row: Vikram ki 2x plus y plus 3z equal to 190, Ankur ki x plus 2y plus 4z equal to 250.**  
> _So every bill is one row: Vikram's is 2x + y + 3z = 190, Ankur's is x + 2y + 4z = 250._
> **In matrix form: coefficients ka grid, into column x, y, z, equal to amounts ka column.**  
> _In matrix form: the grid of coefficients, times the column x, y, z, equals the column of amounts._
> **That is, AX equal to B; A, X aur B alag bhi likho, kyunki yahi form maanga hai.**  
> _That is, AX = B; write A, X and B separately too, because this is the form asked for._

**Board**

- *sentence 0.25* — pulses r2
- *sentence 0.35* — writes "2x+y+3z = 190"
- *sentence 0.62* — pulses r3
- *sentence 0.72* — writes "x+2y+4z = 250"  **[½]**
- *sentence 1.05* — writes "In matrix form,"
- *sentence 1.2* — figure shows brA
- *sentence 1.3* — writes "\mat{5,3,1;2,1,3;1,2,4}\mat{x;y;z} = \mat{160;190;250}"  **[½]**
- *sentence 1.6* — figure shows brB
- *sentence 2.05* — writes "that is, AX = B, where"
- *sentence 2.4* — writes "A = \mat{5,3,1;2,1,3;1,2,4}, X = \mat{x;y;z}, B = \mat{160;190;250}"

## 3. The value of |A|

### s05 · Expand along row 1

> **Ab part two: determinant A ko first row se expand karo, signs plus, minus, plus.**  
> _Now part (ii): expand |A| along the first row, with the signs plus, minus, plus._
> **5 ki row aur column cross out karo, 1, 3, 2, 4 bache: 5 into 4 minus 6.**  
> _Cross out the row and column of 5, and 1, 3, 2, 4 are left: 5 times (4 − 6)._
> **Isi tarah minus 3 into 8 minus 3, aur plus 1 into 4 minus 1.**  
> _In the same way, minus 3 times (8 − 3), and plus 1 times (4 − 1)._
> **Brackets open karo aur batao, determinant A kitna hai?**  
> _Open the brackets and tell me, what is |A|?_

**Board**

- *sentence 0* — figure "expand"
- *sentence 0.1* — heading "(ii)"
- *sentence 1.62* — writes "|A| = 5(4−6)−3(8−3)+1(4−1)"  **[½]**
- *on the right answer* — writes "= −10−15+3" (indent 1)
- *during the praise 1.7* — writes "= −22" (indent 1)  **[½]**
- *sentence 0.75* — figure shows sg1
- *sentence 1.3* — figure shows h11, x11
- *sentence 2.1* — figure swaps ['h11', 'x11'] → ['h12', 'x12']
- *sentence 2.6* — figure swaps ['h12', 'x12'] → ['h13', 'x13']

**Ask (tiles):** Open the brackets: what is |A|?

- ❌ **8**
  > **Yahan middle term plus 15 ban gaya hai.**  
  > _Here the middle term has become plus 15._
  > **Board par 3 ke aage ka sign dekho, phir socho.**  
  > _Look at the sign in front of 3 on the board, then think again._

- ❌ **−28**
  > **Yahan last wala 3 bhi minus ho gaya hai.**  
  > _Here the last 3 has also been subtracted._
  > **1 into 4 minus 1 ke aage kaunsa sign hai, ye dekho, phir socho.**  
  > _See which sign stands in front of 1(4 − 1), then think again._

- ✅ **−22**
  > **Hisaab pakka!**  
  > _Your arithmetic is solid!_
  > **Minus 10, minus 15, plus 3: total minus 22.**  
  > _−10, −15, plus 3: the total is −22._
  > **Ye zero nahi hai, aur yahi baat part three me kaam aayegi.**  
  > _It is not zero, and that very fact will be used in part (iii)._

- ❌ **22**
  > **Number sahi hai, par uska sign kho gaya hai.**  
  > _The number is right, but its sign has been lost._
  > **Pehle dono terms negative aate hain, unka sign saath rakhkar add karo, phir socho.**  
  > _The first two terms both come out negative; keep their signs while adding, and think again._

- **Hint (if idle):**
  > **Pehle teeno brackets ki value nikalo, phir har ek ko uske aage wale number aur sign se multiply karo.**  
  > _First find the value of each of the three brackets, then multiply each by the number and sign in front of it._


## 4. Nine cofactors

### s06 · Does the inverse exist?

> **To determinant A zero nahi hai: isiliye A inverse exists, aur ye line likhni hoti hai.**  
> _So |A| is not zero: that is why A inverse exists, and this line has to be written._
> **Cofactor: row aur column cross out karke bacha determinant, apni position ke sign ke saath.**  
> _A cofactor: the determinant left after crossing out the row and the column, with the sign of its place._
> **First row free me milti hai: part two ke wahi teen brackets, signs plus, minus, plus, to minus 2, minus 5 aur 3.**  
> _Row 1 comes free: the same three brackets from part (ii), signs plus, minus, plus, so −2, −5 and 3._

**Board**

- *sentence 0* — figure "minor"
- *sentence 0.05* — heading "(iii) (a)"
- *sentence 0.5* — writes "Since |A| = −22 ≠ 0, A^{−1} exists."
- *sentence 1.05* — writes "Cofactors of the elements of A:"
- *sentence 2.8* — writes "A_{11} = −2, A_{12} = −5, A_{13} = 3"
- *sentence 2.45* — figure shows sr1
- *sentence 1.5* — pulses grid

### s07 · Row 2 of cofactors

> **Row 2 ke signs minus, plus, minus.**  
> _The signs of row 2: minus, plus, minus._
> **A 2 1: 12 minus 2, 10, sign minus, to minus 10.**  
> _A21: 12 minus 2 is 10, sign minus, so −10._
> **A 2 2: 20 minus 1, 19.**  
> _A22: 20 minus 1, 19._
> **Ab A 2 3 tum nikalo: kaunsi row, kaunsa column, aur kaunsa sign?**  
> _Now you find A23: which row, which column, and which sign?_

**Board**

- *sentence 0.3* — figure shows sr2
- *sentence 1.05* — figure shows h21, x21, c21
- *sentence 1.3* — writes "A_{21} = (−1)^{2+1} \det{3,1;2,4} = −(12−2)"
- *sentence 2.1* — figure swaps ['h21', 'x21', 'c21'] → ['h22', 'x22', 'c22']
- *sentence 3.3* — figure hides h22, x22, c22
- *on the right answer* — figure shows h23, x23
- *during the praise 0.5* — figure shows c23
- *during the praise 1.6* — writes "A_{21} = −10, A_{22} = 19, A_{23} = −7"

**Ask (mcq):** A_{23} = ?

- ✅ **−7**
  > **Sahi, aur sign bhi pakda!**  
  > _Right, and you caught the sign too!_
  > **Row 2, column 3 cross karo: 10 minus 3 is 7, aur 2 plus 3 odd hai, to minus 7.**  
  > _Cross out row 2 and column 3: 10 − 3 = 7, and 2 + 3 is odd, so −7._

- ❌ **7**
  > **Minor sahi hai, par position ka sign chhoot gaya.**  
  > _The minor is right, but the sign of the place was lost._
  > **Signs grid me row 2, column 3 dekho, phir socho.**  
  > _Look at row 2, column 3 of the signs grid, then think again._

- ❌ **−13**
  > **Ye galat row aur column cross out karke aaya hai.**  
  > _This comes from crossing out the wrong row and column._
  > **Row 2 aur column 3 hi cross karo, phir socho.**  
  > _Cross out exactly row 2 and column 3, then think again._

- **Hint (if idle):**
  > **Row 2 aur column 3 cross karo, bache chaar numbers ka determinant lo, phir sign lagao.**  
  > _Cross out row 2 and column 3, take the determinant of the four numbers left, then put the sign._


### s08 · Row 3 of cofactors

> **Row 3 ke signs phir plus, minus, plus.**  
> _The signs of row 3: plus, minus, plus again._
> **A 3 1: 9 minus 1, 8.**  
> _A31: 9 minus 1, 8._
> **A 3 2: 15 minus 2, 13, sign minus, to minus 13.**  
> _A32: 15 minus 2 is 13, sign minus, so −13._
> **A 3 3: 5 minus 6, minus 1.**  
> _A33: 5 minus 6, −1._

**Board**

- *sentence 0.3* — figure shows sr3
- *sentence 1.05* — figure swaps ['h23', 'x23', 'c23'] → ['h31', 'x31', 'c31']
- *sentence 2.05* — figure swaps ['h31', 'x31', 'c31'] → ['h32', 'x32', 'c32']
- *sentence 3.05* — figure swaps ['h32', 'x32', 'c32'] → ['h33', 'x33', 'c33']
- *sentence 3.6* — writes "A_{31} = 8, A_{32} = −13, A_{33} = −1"  **[1]**

## 5. Cofactors to adj A

### s09 · Rows become columns

> **Nau cofactors mil gaye; ab inhe adjoint A me sahi position par rakhna hai.**  
> _We have the nine cofactors; now they must be put in the right positions in adj A._
> **Adjoint A me cofactors ki rows, columns banti hain: diagonal wale wahin rehte hain.**  
> _In adj A the rows of cofactors become columns: the diagonal ones stay where they are._
> **Corner wale exchange hote hain: 3 jaata hai row 3, column 1 me, aur 8 row 1, column 3 me.**  
> _The corner ones are exchanged: 3 goes to row 3, column 1, and 8 to row 1, column 3._
> **To ye minus 5 in teen dashed cells me se kahan jayega?**  
> _So where, among these three dashed cells, will this −5 go?_

**Board**

- *sentence 0* — figure "adj"
- *sentence 1.55* — pulses l11, l22, l33
- *sentence 1.7* — figure shows diag
- *sentence 2.2* — pulses l13, l31
- *sentence 2.45* — figure shows corn
- *sentence 3.15* — figure shows h12
- *sentence 3.5* — figure shows q
- *on the right answer* — figure shows v21
- *during the praise 2.2* — figure swaps ['q'] → ['rest']
- *during the praise 2.7* — status line "Rows of cofactors → columns of adj A"
- *during the praise 3.3* — stamp "Unmoved = no marks"

**Ask (pick):** Where does −5 (A_{12}) go in adj A?

- ❌ **row 1, col 2**
  > **Ye to wahi position hai jahan minus 5 cofactors me hai.**  
  > _This is the very position where −5 sits among the cofactors._
  > **Kuch move nahi hua to ye cofactor matrix hi raha, adjoint A nahi bana, phir socho.**  
  > _If nothing moves, this is still the cofactor matrix and not adj A; think again._

- ❌ **row 3, col 2**
  > **Yahan column number 2 hi raha, sirf row badli hai.**  
  > _Here the column number is still 2; only the row has changed._
  > **Rows ko columns banana hai, to column number bhi badlega, phir socho.**  
  > _Rows have to become columns, so the column number must change too; think again._

- ✅ **row 2, col 1**
  > **Sahi cell!**  
  > _The right cell!_
  > **Row number aur column number exchange hote hain: row 1, column 2 se row 2, column 1.**  
  > _The row number and the column number are exchanged: from row 1, column 2 to row 2, column 1._
  > **Baaki teen bhi isi rule se: minus 10, minus 13, minus 7.**  
  > _The other three follow the same rule: −10, −13, −7._
  > **Cofactors ko bina move kiye likha, to yahin par marks kat-te hain.**  
  > _Write the cofactors without moving them, and this is where marks are lost._

- **Hint (if idle):**
  > **Corner wala 3 dekho: uska row number aur column number aapas me exchange hue the.**  
  > _Look at the corner 3: its row number and column number were exchanged with each other._


## 6. The inverse and the sign of |A|

### s10 · The sign of |A|

> **To adjoint A ready hai, ab formula: A inverse equal to 1 by determinant A, into adjoint A.**  
> _So adj A is ready; now the formula: A inverse equals 1 by |A|, times adj A._
> **Determinant A minus 22 hai, to aage minus 1 by 22 aata hai.**  
> _|A| is −22, so minus 1 by 22 comes in front._
> **Ye minus sign grid ke andar jayega, to row 1 kya banegi?**  
> _This minus sign goes inside the grid, so what will row 1 become?_

**Board**

- *sentence 0.1* — writes "adj A = \mat{−2,−10,8;−5,19,−13;3,−7,−1}"  **[½]**
- *sentence 0.5* — writes "∴ A^{−1} = {1/|A|} adj A"
- *sentence 1.45* — writes "= −{1/22} \mat{−2,−10,8;−5,19,−13;3,−7,−1}" (indent 1)
- *on the right answer* — writes "= {1/22} \mat{2,10,−8;5,−19,13;−3,7,1}" (indent 1)  **[½]**

**Ask (mcq):** The minus sign goes inside. Row 1 becomes?

- ✅ **2, 10, −8**
  > **Perfect finish!**  
  > _A perfect finish!_
  > **Minus andar gaya to har entry ka sign change hua: 2, 10, minus 8.**  
  > _The minus went inside, so every entry changed its sign: 2, 10, −8._
  > **Yahi final answer hai: 1 by 22 into ye grid.**  
  > _This is the final answer: 1 by 22 times this grid._

- ❌ **−2, −10, 8**
  > **Ye row to waisi ki waisi hai, to determinant A ka minus sign kahan gaya?**  
  > _This row is just as it was, so where did the minus sign of |A| go?_
  > **Sign ko drop nahi kar sakte, use entries tak le jao, phir socho.**  
  > _The sign cannot be dropped; carry it to the entries and think again._

- ❌ **2, 10, 8**
  > **Yahan sirf negative entries badli hain, positive 8 waisa hi reh gaya.**  
  > _Here only the negative entries have changed; the positive 8 stayed as it was._
  > **Minus se multiply karne par positive number ka kya hota hai, phir socho.**  
  > _What happens to a positive number when it is multiplied by minus; think again._

- **Hint (if idle):**
  > **Minus 1 by 22 ko, plus 1 by 22 into minus 1 samjho, aur minus 1 se row 1 ki teeno entries multiply karo.**  
  > _Think of minus 1 by 22 as plus 1 by 22 times −1, and multiply all three entries of row 1 by −1._


## End

> **Dekha, teen bills se directly A, aur A se A inverse: ek bhi equation solve nahi hui.**  
> _See, the three bills gave A directly, and A gave A inverse: not a single equation was solved._
> **Yaad rakho: ek bill, ek equation, A ki ek row; adjoint A me rows, columns banti hain.**  
> _Remember: one bill, one equation, one row of A; in adj A the rows become columns._
> **Aur determinant A ka sign har entry tak pahunchta hai.**  
> _And the sign of |A| reaches every entry._
> **Phir X equal to A inverse B: pen ₹ 10, bag ₹ 20, box ₹ 50; tumhara guess kitna paas tha?**  
> _Then X = A inverse B: pen ₹ 10, bag ₹ 20, box ₹ 50; how close was your guess?_

**Remember:** One bill = one equation = one row of A · adj A: rows of cofactors become columns · {1/|A|}: the sign of |A| reaches every entry

## Word cards

- **instrument box** — A geometry box: compass, divider, set squares and protractor. _One of the three items on every bill._
- **respectively** — In the same order. _The three letters follow the order of the three items in the question._
- **coefficient** — The number that multiplies an unknown. _“1 bag” has coefficient 1, so the equation shows just y._
- **minor** — The determinant left when the row and the column of an element are crossed out. _For the element 5, the numbers 1, 3, 2, 4 are left._
- **cofactor** — The minor with the sign of its place: plus or minus. _Along the first row the signs go plus, minus, plus._
- **adjoint (adj A)** — The matrix of cofactors with its rows written as columns. _It is the grid that 1 by |A| multiplies to give the inverse._
- **non-singular** — A square matrix whose determinant is not zero. _Only such a matrix has an inverse; that is why the “Since …” line is written._
