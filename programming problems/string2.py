a = (input("Enter a string"))  
i, j = 0, len(a) - 1  
is_palindrome = True  

while i < j:
    if a[i] != a[j]:  
        is_palindrome = False
        break
    i += 1
    j -= 1

if is_palindrome:
    print("Yes") 
else:
    print("No")








