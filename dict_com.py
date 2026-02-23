tuple1= (10,2,3,5)
tuple2 = (3,4,5,1)

final_Result = ()

for i in range (len(tuple1)):
    result = tuple1[i] ** tuple2[i]
    final_Result = final_Result + (result,)

print (final_Result)