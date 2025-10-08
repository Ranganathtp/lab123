def custom_output(input_str):
    if len(input_str)>3:
        result=input_str[0]+input_str[1]+input_str[4:]
    elif len(input_str)==2:
        result=input_str*2
    elif len(input_str)==1:
        result=input_str*5
    else:
        result=input_str
    return result
    
print(custom_output("python"))
print(custom_output("ha"))
print(custom_output("a"))


def check_and_concatenate(input_str):
    if input_str[-1] == 'a':
        print("hello",input_str)
    else:
        print("welcome",input_str)
        
check_and_concatenate("sundhar")
check_and_concatenate("kumara")

def change_characters(string):
    result = ""
    for i in range(len(string)):
        if len(string) % 2 == 0:
            if i % 2 == 0:
                result += "1"
            else:
                result += string[i]
        else:
            if i % 2 != 0:
                result += "0"
            else:
                result += string[i]
    return result


print(change_characters("Sundhar"))
print(change_characters("kumara"))