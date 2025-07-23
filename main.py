
#start with lowest possible sum from strings
def max_sum_digits(strings):
    max_sum = 0 

    for s in strings:
        digit_sum = 0 #reset sum for string

        #loop through each char in string
        for char in s:
            #is it a digit 
            if char.isdigit():
                digit_sum += int(char)  #add digit to total sum

       #check if highest sum
        if digit_sum > max_sum:
            max_sum = digit_sum

    return max_sum #return max sum



#array inputs
strings = ["c6h2lo3", "urquh4r7", "p3jdhs9xds", "4w3s0m3", "h3110world", "abc12three", "jfhfdj49d"]
result = max_sum_digits(strings)
print("The max sum in the array of strings is", result) #user can see