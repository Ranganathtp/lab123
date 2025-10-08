def sort_string(string):
    elements = string.split(",")
    sorted_elements = sorted(elements)
    result = ",".join(sorted_elements)
    return result

# Testing the function
print(sort_string("""nnn,mmm,lll"""))
print(sort_string("""ccc,bbb,aaa"""))