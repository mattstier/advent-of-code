from functools import reduce
def get_nums(path: str) -> list[int]:
    with open(path, "r", encoding="utf-8") as f:
        nums = [int(num) for num in f.readlines()]
    return nums

def get_most_common(nums: list[int], size=3) -> list[int]:
    counts = dict()
    # construct count dict
    for num in nums:
        if counts.get(num):
            counts[num] += 1
        else:
            counts[num] = 1 
    sorted_counts = sorted(counts.items(), key=lambda i: i[1], reverse=True)

    most_common = list()
    for i in range(size):
        most_common.append(sorted_counts[i][0])
    return most_common

def main():
    nums = get_nums("./nums.txt")
    nums = get_most_common(nums)
    print(nums)
    answer = reduce(lambda x, y: x * y, nums) 
    print(answer)

if __name__ == "__main__":
    main()
