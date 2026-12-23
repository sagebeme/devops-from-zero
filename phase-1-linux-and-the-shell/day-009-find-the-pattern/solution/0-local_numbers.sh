# From ~/phones.txt, print the lines that are exactly 07 or 01 and then 8 digits.
grep -E '^0[17][0-9]{8}$' ~/phones.txt
