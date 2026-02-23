from loguru import logger

def sum_all (*args):
    count = 0
    for all_num in args:
        count += all_num
    logger.info(f"Total_Count_of_all_number: {count}")

numbers = map(int, input("Enter numbers: ").split())
 
sum_all(*numbers)



