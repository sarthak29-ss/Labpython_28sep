#question 5
# def even_numbers(limit):
#     for number in range(2, limit + 1, 2):
#         yield number

# for number in even_numbers(10):
#     print(number)


#if
def even_numbers(limit):
    for number in range(2, limit + 5, 2):
        yield number

for number in even_numbers(24):
    print(number)
