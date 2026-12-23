# From ~/messages.txt, print only the order numbers (DL- and 5 digits), one per line.
grep -oE 'DL-[0-9]{5}' ~/messages.txt
