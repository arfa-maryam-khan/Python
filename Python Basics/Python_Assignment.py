#Question1:
def largest_difference(lst):
    max_val = 0 #store the largest difference found so far

    #compare each element with all elements that come after it
    for x in range(0,len(lst)):
        val1 = lst[x]
        for y in range(x+1,len(lst)):
            val2 = lst[y]
            #update max_val if current difference is larger or equal
            if val2-val1 >= max_val:
                max_val = val2-val1
    return max_val

print(largest_difference([1, 2, 90, 10, 110]))

#Question2:
def first_non_repeating_char(string):
    #check each character in the string one by one
    for char in string:
        count = 0
        #count how many times this character appears in the entire string
        for c in string:
            if c == char:
                count += 1

        #if the character appears only once, return it immediately
        if count == 1:
            return char
    #if no non-repeating character found, return None
    return None

print(first_non_repeating_char("aabcc"))

#Question3:
def permutation_strings(str1, str2):
    #if lengths differ, they can't be permutations
    if len(str1) != len(str2):
        return False
    #check if each character in str1 appears in str2
    for x in range(len(str1)):
        if str1[x] not in str2:
            return False
    return True
    
print(permutation_strings('abc', 'bca'))

#Question4:
def second_largest_unique(nums):
    unique_nums = []
    #find all unique numbers (occurring exactly once)
    for num in nums:
        count = 0
        for n in nums:
            if n == num:
                count += 1
        if count == 1:
            unique_nums.append(num)
    #if less than 2 unique numbers, return None
    if len(unique_nums) < 2:
        return None
    
    #sort unique numbers in descending order
    for i in range(len(unique_nums)):
        for j in range(i + 1, len(unique_nums)):
            if unique_nums[j] > unique_nums[i]:
                temp = unique_nums[i]
                unique_nums[i] = unique_nums[j]
                unique_nums[j] = temp

    return unique_nums[1]

print(second_largest_unique([4, 5, 6, 6, 7]))

#Question5:
def distinct_pairs_of_integers(lst, target):
    pairs = 0
    #check all pairs and count those whose sum is target
    for x in range(0,len(lst)):
        val1 = lst[x]
        for y in range(x+1,len(lst)):
            val2 = lst[y]
            if val1+val2 == target:
                pairs=pairs+1
    return pairs
    
print(distinct_pairs_of_integers([1, 2, 3, 4, 3, 6], 6))

#Question6:
def remove_duplicates(lst):
    new_lst = []

    #append only if element not already in new_lst
    for x in lst:
        if x not in new_lst:
            new_lst.append(x)
    return new_lst

print(remove_duplicates([1, 2, 2, 3, 4, 5, 1]))

#Question7:
def subsets_of_list(nums):
    result = [[]] 
    
    #for each number, add it to existing subsets to create new subsets
    for num in nums:
        new_subsets = []
        for subset in result:
            new_subset = subset + [num]
            new_subsets.append(new_subset)
        result = result + new_subsets
    
    return result

print(subsets_of_list([1, 2, 3]))

#Question8:
def length_of_longest_increasing_subsequence(nums):
    n = len(nums)
    max_len = 0

    #check subsequences starting from each index
    for i in range(n):
        current = nums[i]
        length = 1

        for j in range(i + 1, n):
            if nums[j] > current:
                current = nums[j]
                length += 1

        if length > max_len:
            max_len = length

    return max_len

print(length_of_longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]))

#Question9:
def maximum_product(lst):
    product = 1
    #check product of all pairs
    for x in range(0,len(lst)):
        val1 = lst[x]
        for y in range(x+1,len(lst)):
            val2 = lst[y]
            if val1*val2 >= product:
                product = val1*val2
    return product
    
print(maximum_product([1, 10, -5, 1, 100]))

#Question10:
def most_frequent_character(string):
    freq = {}
    
    #count characters
    for char in string:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

    max_count = 0
    result_char = ''
    
    #find max frequency character (smallest lex if tie)
    for char in freq:
        if freq[char] > max_count:
            max_count = freq[char]
            result_char = char
        elif freq[char] == max_count:
            if char < result_char:
                result_char = char

    return result_char

print(most_frequent_character('aabbbc'))

#Question11:
def primes_less_than_n(num):
    for n in range(2, num):
        is_prime = True
        for i in range(2, n):
            if n % i == 0:
                is_prime = False
                break
       if is_prime: #if num is prime then print
            print(n)

primes_less_than_n(10)

#Question12:
def variable_sum(*args):
    result = 0
    for arg in args: #iterating through all args
        result += arg
    return result

print(variable_sum(2, 3, 4))

#Question13:
def highest_score_student(student_marks):
    max_score = 0
    max_score_student = None
    for key, val in student_marks.items(): 
        if val>max_score: #if score greater than max then store its data
            max_score=val
            max_score_student=key
        else:
            continue
    
    return max_score_student

print(highest_score_student({"Alice": 85, "Bob": 90, "Charlie": 92}))

#Question14:
def lambda_on_list(lst, func):
    updated_lst = []
    for x in lst: #execute lambda for each element of list
        updated_lst.append(func(x))
    return updated_lst

print(lambda_on_list([1, 2, 3, 4], lambda x: x ** 2))


#Question15:
def sum_or_multiply(*args, **kwargs):
    operation = kwargs.get('operation', None)
    
    if operation == 'multiply': #if multiply loop through args and multiply all
        result = 1
        for arg in args:
            result = result*arg
    else:
        result = 0
        for arg in args: #else loop through args and sum all
            result = result+arg
    return result

print(sum_or_multiply(1,2,3,4, operation='multiply'))
