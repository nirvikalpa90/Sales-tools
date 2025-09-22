
# Variables and Data types
rep_name = "lizzy"  # String: Sales rep
deals = [8000, 12000, 8000, 8500]  # List: Deal amounts
rep_stats = {"Name": rep_name, "Deal Count": len(deals)}  # Dict: Stats

# Loop to sum deals
total_revenue = 0
for deal in deals:
    total_revenue += deal

if total_revenue > 35000:
    status = "top"
elif total_revenue > 20000:
    status = "Solid"
else:
    status = "Needs Improvment"

rep_stats["Total Revenue"] = total_revenue
rep_stats["Status"] = status
print(rep_stats)
