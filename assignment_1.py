from loguru import logger

str = input("enter a email id: \n")

logger.info(f"Entered email is : {str}")

new_Str = str.split("@")

logger.info (f"Prefix of your email id {new_Str}")

length  = len(new_Str[0])

print (length)

encrypted_name = ""

for i in range(length):
    if i == 0 or i == (length -1):
        encrypted_name = encrypted_name + new_Str[0][i]
    else: 
        encrypted_name = encrypted_name + "*"

logger.info(f"Encrypted only name{encrypted_name}")

final_encrypted = encrypted_name +"@"+ new_Str[1]

print (final_encrypted)


