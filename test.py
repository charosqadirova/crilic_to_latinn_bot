from transliterate import to_cyrillic, to_latin

s = input()
if s.isascii():
    print(to_cyrillic(s))
else:   
 print(to_latin(s))