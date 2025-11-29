import sys
if len(sys.argv)==3:
    script_name=sys.argv[0]
    name1=sys.argv[1]
    name2=sys.argv[2]

else:
    name1="gadag"
    name2="madam"

if name1==name1[::-1]:
    print(f"{name1} is a palindrome")   
else:
    print(f"{name1} is not a palindrome")

if name2==name2[::-1]:
    print(f"{name2} is a palindrome")       
else:
    print(f"{name2} is not a palindrome")