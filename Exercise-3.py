#Simple interest calculator

profit=int(input("Enter your profit: "))
rate=int(input("Enter your rate: "))
time=int(input("Enter your time: "))

SI = (profit*rate*time)/100

print("Your Simple Interest: ", SI)