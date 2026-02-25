# # import sys

# # if len(sys.argv) == 2:
# #    print ("enter 2 names")
# #    sys.exit()
# # full_name = sys.argv[1]
# # last_name = "".join(sys.argv[2:])
# # email = full_name.lower().replace(" ", ".") + last_name + "@company.com"

# # print("\n--- your profile ---")
# # print(full_name)

# # # print(f"your comapny email id is : {email}")

# name = "my name is reshi and his , id is 1234"

# customer_name = name .split(",")[1].split(" ")[3]

# print (f"booking id is {customer_name}")


# def add (*args):
#     count = 0
#     for num in args:
#         count+=num
#     return count

# abc = add(5,4,10,9,8,6,4,34,546,23,545,234)
# print(abc)


# from loguru import logger
# class abc:
#     def __init__ (self,a,b):
#         addition= a + b
#         logger.info(f"Addition of {a} & {b} is: {addition}")


# call = abc(10,5)


# # Step 1: Write to file
# with open("input.txt", "w") as file:
#     file.write("I have created a file through code\n")

# # Step 2: Read from file
# with open("input.txt", "r") as file:
#     content = file.readline()
#     print(content)

# try:
#     a = input("enter the file_name in .txt format ")
#     with open (f"{a}","r") as file:
#        content = file.readline()
#        print (content)
# except FileNotFoundError: 
#     print("file does not exists")

# from functools import reduce

# import yaml 
# import snowflake.connector
# with open("conifg.yaml","r") as file:
#     config = yaml.safe_load(file)
# conn = snowflake.connector.connect(config)
# cursor = conn.cursor()
# cursor.execute ("select your query")
# result = cursor.fetchone()
# print(result)
# cursor.close()
# conn.close()

from functools import partial
def addition(user_name, domain):
    return f"{user_name}@{domain}"
gmail = partial(addition, domain="gmail.com")
print(gmail("reshi"))
    