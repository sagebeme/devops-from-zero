# Print the visitors report for the log file given as the first argument. The README shows the exact format.
log="$1"
pages() { sed 's/?.*//' | sort | uniq -c | sort -k1,1nr -k2 | awk '{print "  " $1, $2}'; }

echo "Duka Letu visitors report"
echo "Requests: $(wc -l < "$log")"
echo "Visitors: $(awk '{print $1}' "$log" | sort -u | wc -l)"
echo "Top pages:"
awk '{print $7}' "$log" | pages | head -n 3
echo "Missing pages:"
awk '$9 == 404 {print $7}' "$log" | pages
echo "Errors: $(awk '$9 >= 500 {n++} END {print n + 0}' "$log")"
echo "Busiest hour: $(awk -F: '{print $2}' "$log" | sort | uniq -c | sort -k1,1nr -k2 | awk 'NR == 1 {print $2}')"
