


with open("DayOne/data.txt", "r") as file:
    data = file.readlines()
    file.close()
nums = [int(line.replace("\n", "")) for line in data]
nums_set = set(nums)
print(nums_set)
lowest = []
lowest_count = []
for num in nums_set:
    num_of = nums.count(num)
    if num_of == 2:
            lowest_count.append(num_of)
            lowest.append(num)


print(lowest)
print(lowest_count)
