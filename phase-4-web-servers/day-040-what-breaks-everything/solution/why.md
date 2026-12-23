<!-- One line for each machine you added: NAME: what happens now when the other one fails -->
lb-02: takes over the shop's address when lb-01 stops answering
db-02: already holds a copy of the orders, so it can be made the main database when db-01 dies
