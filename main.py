# profit loss calculator
cp = int(input("Enter the cost price: "))
sp = int(input("enter the selling price: "))
if sp > cp:
    profit= sp - cp
    print(f"you have gained {profit} in profit")
else:
    loss = cp - sp
    print(f"you have a loss of {loss}")