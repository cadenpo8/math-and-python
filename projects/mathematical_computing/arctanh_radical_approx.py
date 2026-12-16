x = int(input("What root would you like to solve (input number only) \n"
"example - for sqrt(2) input 2 only: "))
index = int(input("What is the index of the root (number only) \n"
"Example - sqrt = 2, cube root = 3, etc: "))
total_power = int(input("To what would you like to raise the root to: "))


ln_val = 0
for i in range(x * 9): # Did it 9 times as depending on the radicand and index the number may not converge fast enough to approximate.
    ln_val = ln_val + ((x-1)/(x+1))**((2*i)+1)/((2*i)+1) # Arctanh (Hyperbolic inverse tanget) series finds the inverse log while converging extremely fast.
ln_val = 2 * ln_val * (total_power/index) # The series is then mulitplied by 2 but when taking in account for log properties you take down the fractional exponent.
e = 2.718281828459045 # Instead of writing a series and using more lines of code I decided to just hard estimate Eulers number.
print(e ** ln_val) # Undos the taking of the radical thus printing the radicals extremely precise estimate of the originial equation with no functions, just a real number.
