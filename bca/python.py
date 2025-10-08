# mention your name as a string
f_name="RANGANATH"
l_name="TP"
print(f_name)
print(l_name)

# merging the strings/concatenate
print(f_name + " " + l_name)

#using string modifying methods
#uppercase
print(f_name.upper())

#lowercase
print(l_name.lower())

#whitespace
a="ranganath,tp! "
print(a.strip())

#replace your name with father's name
print(a.replace("ranganath","prakash"))

#spliting first name and last name
print(a.split("_"))

#using f()to mention age
age = 20
txt = f"my name is ranganath,i am {age}"
print(txt)


# merging clg name,sem,and passing year
student = list(("clg_name:RRIMS","sem:6","pass_yr:2024"))
print(student)


#highlight the clg name and current sem
us="we are so called \'6th sem\'students of\"rr institution\"college."
print(us)


