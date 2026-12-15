def average_score(list_of_num):
    average = []
    for num in list_of_num:
        if num < 0 or num > 100:
            continue
        average.append(num)

    if not average:
        return 0

    return round(sum(average) / len(average), 1)


print(average_score([80, 90, 100]))  # expected: 90.0
print(average_score([50, -5, 150, 70]))  # expected: 60.0
print(average_score([]))  # expected: 0
print(average_score([-5, 200]))  # expected: 0
