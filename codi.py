# Check alphabet using ASCII range without ord()
ch = input("Enter a character: ")

if ('A' <= ch <= 'Z') or ('a' <= ch <= 'z'):
    print(ch, "is an alphabet.")
else:
    print(ch, "is not an alphabet.")
