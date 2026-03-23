'''
    A program for computing GCD of 2 numbers given in string format
'''
word_to_number_mapping = {
    'one': 1, 'two': 2, 'three': 3,
    'four': 4, 'five': 5, 'six': 6,
    'seven': 7, 'eight': 8, 'nine': 9,
    'zero': 0
}

def word_extractor_and_mapper(number_str,start,end,number):
    '''
        Extracts words from the str 
        repr of number and map it to
        corresponding number and
        return it.
    '''
    if number_str == '':
        return number
    if number_str[start:end] in word_to_number_mapping.keys():
        number *= 10
        number += word_to_number_mapping[number_str[start:end]]
        return word_extractor_and_mapper(number_str[end:],0,3,number)
    else:
        return word_extractor_and_mapper(number_str,0,end+1,number)

def gcd(num1,num2):
    '''
        Calculates GCD of the two numbers
        and returns it.
    '''
    if num2 < num1:
        return gcd(num2,num1)
    
    if num2 % num1 == 0:
        return num1
    else:
        return gcd(num2%num1,num1)
    
if __name__ == "__main__":
    num1,num2 = 0,0
    num1 = word_extractor_and_mapper('twosix',0,3,num1)
    num2 = word_extractor_and_mapper('twofour',0,3,num2)
    result = gcd(num1,num2)
    print(f"GCD of {num1} and {num2}: {result}")
    