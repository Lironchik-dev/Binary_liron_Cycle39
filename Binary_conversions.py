def dec_to_bin(num, size):
    if num < 0:
        return "cant convert negative numbers"
    binary_str = bin(num)[2:]
    return binary_str.zfill(size)

print(dec_to_bin(0, 8))

def convert_to_2_complement(bin_num):
    result = ''
    for bit in bin_num:
        if bit == '0':
            result += '1'
        else:
            result += '0'
    
    result = list(result)


    for i in range(len(result) -1, -1, -1):
        if result[i] == '0':
            result[i] = '1'
            break
        else:
            result[i] = '0'
    return ''.join(result)

print(convert_to_2_complement('00000111'))
    