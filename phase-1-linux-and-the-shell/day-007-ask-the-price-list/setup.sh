#!/usr/bin/env bash
# The price list.
mkdir -p /srv/duka
cat > /srv/duka/prices.csv <<'E'
item,category,supplier,price_kes
Unga 2kg,flour,Bidii Traders,160
Milk 500ml,dairy,Zuri Dairy,60
Sugar 1kg,dry,Bidii Traders,150
Yoghurt,dairy,Zuri Dairy,95
Chapati flour 1kg,flour,Bidii Traders,98
Matches,home,Soko Supplies,9
MILK powder 250g,dry,Zuri Dairy,310
Soap,home,Soko Supplies,45
Candle,home,Soko Supplies,15
Rice 1kg,dry,Bidii Traders,190
Flour sieve,home,Jua Kali Metals,220
Ghee 500g,dairy,Zuri Dairy,480
Salt 500g,dry,Bidii Traders,30
E
