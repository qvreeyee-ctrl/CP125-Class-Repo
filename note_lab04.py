temperatures = [31, 28, 34, 29, 33]
print(len(temperatures))        #jumlah element
print(min(temperatures))
print(max(temperatures))
print(sum(temperatures))        #hasil tambah semua nombor

print(sum(temperatures) / len(temperatures)) #macam purata


#when some list have a mix DATA TYPE the program will error 

marks = [85, "90", 78]  #85 is int , "90" seen as str
print(sum(marks))

# adding element on list
marks = [45, 82, 67, 91, 55]
passed = []  #start w empty list

for item in marks:
    if item >= 60:
        passed.append(item)     #here

print(passed)
print(len(passed))