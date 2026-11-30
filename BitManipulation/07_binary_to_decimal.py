def bin_to_dec(bin_str):
    ans = 0
    k = 1
    for i in bin_str[::-1]:
        ans += int(i) * k
        k *= 2
    return ans

print(bin_to_dec("1010101"))
print(bin_to_dec("11111111"))
print(bin_to_dec("10000000"))