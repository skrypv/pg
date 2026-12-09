def bin_to_dec(binarni_cislo):
    binarni_cislo = str(binarni_cislo)
    vysledek = 0

    for cislice in binarni_cislo:
        vysledek = vysledek * 2 + int(cislice)

    return vysledek

def test_bin_to_dec():
    assert bin_to_dec("0") == 0
    assert bin_to_dec(1) == 1
    assert bin_to_dec("100") == 4
    assert bin_to_dec(101) == 5
    assert bin_to_dec("010101") == 21
    assert bin_to_dec(10000000) == 128

    test_bin_to_dec()

print(bin_to_dec("10011101"))
print(bin_to_dec(101))

