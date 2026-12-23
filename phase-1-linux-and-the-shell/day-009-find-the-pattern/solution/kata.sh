# Kata: Hide the Number. Print ~/phones.txt with local numbers like 0712345678 shown as 0712****78
sed -E 's/^(0[17][0-9]{2})[0-9]{4}([0-9]{2})$/\1****\2/' ~/phones.txt
