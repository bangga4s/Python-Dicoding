var_array = [i for i in range(101)]

total_sum = 0
for num in var_array:
    total_sum += num
count_elements = len(var_array)
if count_elements > 0:
    result = total_sum / count_elements
else:
    result = 0
print(result)