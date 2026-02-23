from loguru import logger
unique_names = set()
try:
    with open ("input.txt","r") as f :
        if f.readline() == "":
           logger.info (f"{f.name} File is empty")
           raise Exception("File is empty")
        else:
            logger.info(f"{f.name} is not empty")
            for line in f:
                names = line.split(',')[1].strip().strip('"')
                unique_names.add(names)   
except FileNotFoundError: 
    logger.info(f" file does not exists")
except Exception as e:
    logger.info(f"error occured {e}")

for names in unique_names:
    print(names)

