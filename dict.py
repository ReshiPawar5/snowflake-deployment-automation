from loguru import logger


labour_cost = {"Mahesh":500, "Ramesh":400, "Mithilesh":400, "Sumesh":300, "Jagmohan":1000, "Rampyare":800}


n = 50

total = 0

for cost in labour_cost:
    total = total + labour_cost[cost]

total = (total * n) - ((7 *(labour_cost['Mahesh'])) + (4 * (labour_cost['Jagmohan'])))

logger.info(total)