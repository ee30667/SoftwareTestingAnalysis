# code_rabbit_test.py

def calculate_average(numbers):
    total = 0
    count = 0

    for n in numbers:
        if n >= 0:
            total += n
            count += 1
        else:
            total += 0  # unnecessary line (CodeRabbit should flag this)

    if count == 0:
        return 0

    return total / count


def find_max(numbers):
    max_val = numbers[0]  # potential bug if list is empty

    for i in range(len(numbers)):
        if numbers[i] > max_val:
            max_val = numbers[i]
        else:
            max_val = max_val  # redundant

    return max_val


def process_data(data):
    result = []

    for i in range(len(data)):
        if data[i] % 2 == 0:
            result.append(data[i] * 2)
        elif data[i] % 3 == 0:
            result.append(data[i] * 3)
        else:
            result.append(data[i])

    return result


# main execution
if __name__ == "__main__":
    nums = [5, -2, 10, 3, 8, -1]

    avg = calculate_average(nums)
    maximum = find_max(nums)
    processed = process_data(nums)

    print("Average:", avg)
    print("Max:", maximum)
    print("Processed:", processed)
