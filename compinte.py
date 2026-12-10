p=float(input("Enter principal amount:"))
t=float(input("Enter time:"))
r=float(input("Enter rate:"))
amount=p*(1+r/100)**t
ci=amount-p
print("Compound interest:",ci)
