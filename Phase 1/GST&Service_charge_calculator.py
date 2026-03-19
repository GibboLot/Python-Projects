#This is a GST + Service Charge calculator

#---User input Subtotal amount---
X = float(int(input("The SubTotal is: ")))

#---GST and Service Charge---
GST = 0.09
Service_Charge = 0.10

#---Calculate Final Total---
Final_Total = round(X + (X * GST) + (X * Service_Charge), 2)

print("Final Total is: ", Final_Total)