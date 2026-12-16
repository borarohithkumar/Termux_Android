def manualstrpresence(substr, string):
    str_len = len(string)
    substr_len = len(substr)
    if substr_len <= 0:
        return True
    if str_len <= 0 or str_len < substr_len:
        return False
    for str_ptr in range(str_len - substr_len + 1):
        match = True
        for substr_ptr in range(substr_len):
            if substr[substr_ptr] != string[str_ptr + substr_ptr]:
                match = False
                break
        if match:
            return True
    return False
string = input("Enter String: ")
substr = input("Enter SubString: ")
print(manualstrpresence(substr, string))
