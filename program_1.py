word_to_digit = {
    "zero": "0",
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "nine": "9"
}

digit_to_word = {v: k for k, v in word_to_digit.items()}


def word_to_number(s):
    if s == "":
        return ""
    
    for word in word_to_digit:  
        if s.startswith(word):
            return word_to_digit[word] + word_to_number(s[len(word):])
    
    raise ValueError("Invalid input")


def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)


def number_to_word(n):
    n = str(n)
    
    if n == "":
        return ""
    
    return digit_to_word[n[0]] + number_to_word(n[1:])


def compute_gcd_words(s1, s2):
    try:
        num1 = int(word_to_number(s1))
        num2 = int(word_to_number(s2))
    except:
        return "Invalid Input"
    
    result = gcd(num1, num2)
    
    return number_to_word(result)


print(compute_gcd_words("onezero", "twozero"))  
print(compute_gcd_words("twosix", "twofour"))  