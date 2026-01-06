from datascience import *
import numpy as np
%matplotlib inline
import matplotlib.pyplot as plots
plots.style.use('fivethirtyeight')

#The original table contains columns of sensitive information, including donor first and last names, email, transaction ID, reference information, and currency code.
#These columns were deleted using Microsoft Excel to ensure donors' privacy and to eliminate irrelevant data.
#The table we are working with only includes Payout Date, Donation Date, Program Name, and Net Amount from Jan 2025 to Oct 2025 for online donations for The Survivor Mitzvah Project.
raw_donors_table = Table.read_table("PayPal Giving Fund January 2025 to October 2025.csv")
donors_table = raw_donors_table.select("Payout Date","Program Name","Net Amount")

net_amount_edited = make_array()
for i in donors_table.column("Net Amount"): #Numbers in the Net Amount column are strings and have a $ symbol in front of them
    replaced = i.replace("$","").replace(",","") #In this loop, the $ symbol was eliminated in every number
    net_amount_edited = np.append(net_amount_edited,replaced)
    net_amount_edited = np.array(net_amount_edited,dtype=float) #Every number was converted from strings to floats to make numerical operations possible
donors_table_clean = donors_table.with_columns("Net Amount",net_amount_edited)

#We want to display donations in 2025 by the online platform where the donation was made.
grouped_by_platform = donors_table_clean.group("Program Name",np.sum).select("Program Name","Net Amount sum").relabeled("Program Name","Platform") #Sum the donations by each online platform
grouped_by_platform.barh("Platform") #Online platforms are categorical variables, so a bar chart is ideal.
plots.title("Online Donations by Platform in 2025"); 

#We want to display donation in 2025 by month when the donation was received by The Survivor Mitzvah Project -- Payout Date
grouped_by_payout_date = donors_table_clean.select("Payout Date","Net Amount").group("Payout Date",np.sum).sort("Payout Date",descending=False) #Net Amount sum is sorted by Payout Date, but October is second row on the Payout Date Column instead of the last row.
months_array = make_array("Jan","Feb","Mar","Apr","May","June","July","Aug","Sept","Oct")
net_amount_by_months = make_array(200,255.1,1693.21,36.7,1179.43,316.31,28.4,26.2,2787.55,511.67) #Put the donation amount in October towards the end manually, since it is not correctly sorted
grouped_by_payout_date = grouped_by_payout_date.with_columns("Payout Date",months_array,"Net Amount sum",net_amount_by_months).relabeled("Payout Date","Payout Month")
grouped_by_payout_date.barh("Payout Month") #Months are categorical variables, so a bar chart is ideal.
plots.title("Online Donations by Month in 2025");
