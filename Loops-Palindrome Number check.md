## Loops in Python: Palindrome Number Checker

## 🎯 Aim
To write a Python program that checks whether a given number is a **palindrome** using loops.

## 🧠 Algorithm
1. Get input from the user and assign it to a variable `num`.
2. Assign the value of `num` to a temporary variable `temp`.
3. Initialize a variable `rev` to 0 (used to store the reversed number).
4. Use a `while` loop to reverse the digits:
   - While `temp > 0`:
     - `rev = (10 * rev) + temp % 10`
     - `temp = temp // 10`
5. After the loop, compare `rev` with `num`:
   - If equal, print that the number is a palindrome.
   - Else, print that it is not a palindrome.

## 🧾 Program
<img width="1100" height="600" alt="palindrome_number_checker" src="https://github.com/user-attachments/assets/af22cef4-c3b4-4c63-adcf-938d542bdc9e" />

## Output
<img width="1482" height="881" alt="Screenshot 2026-12-11 200205" src="https://github.com/user-attachments/assets/314bf751-50ce-40eb-a68e-450ddc901077" />

## Result
Thus, the program checks whether the entered number is a palindrome using a while loop.
