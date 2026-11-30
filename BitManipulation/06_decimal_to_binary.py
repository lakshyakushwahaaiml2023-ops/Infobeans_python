def dec_to_bin(num):
    ans = ""
    while num != 0:
        if num % 2 == 0:
            ans += "0"
        else:
            ans += "1"
        num //= 2
    return ans

print(dec_to_bin(85))