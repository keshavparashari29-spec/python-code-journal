
# string methods 

# 1. upper()
str1="keshav parashari"
print("uppercase::",str1.upper())

# 2. lower()
str2="KESHAV parashari"
print("lowercase::",str2.lower())

# 3. endswith()
str3="keshav is good boy"
print("endswith()",str3.endswith("oy"))

# 4. statswith()
str4="keshav is good boy"
print("endswith()",str3.startswith("ke"))

# 5. strip()
str5=" keshav !!!!!!"
print(str5.strip("!"))

# 6. rstrip()
str6="!!!!! keshav parashari   !!!!!"
print(str6.rstrip("!"))


# 7. lstrip()
str7="!!!!!      keshav parashari   !!!!!"
print(str7.lstrip("!"))

# 8. replace()
str8="keshav parashari 00"
print(str8.replace("parashari","thakur"))
print(str8.replace("00","123"))

# 9. index()
str9="keshav parashari"
print(str9.index("p"))

# 10. islower()
str10="keshav parashari"
print(str10.islower())

# 11. isupper()
str11="KESHAV PARASHARI"
print(str11.isupper())

#12.isnumeric
str12=" keshav parashari112233"
print(str12.isnumeric())

# 13. swapcase
str13="keshav PARASHARI "
print(str13.swapcase())

# 14. isdigit()
str14="keshav"
print(str14.isdigit())

# 15.istitle()
str15="Keshav Parashari "
print(str13.istitle())








