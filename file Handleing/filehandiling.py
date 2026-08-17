"""
#file handling refers to process of performing actions on a file
1.Store data permentalty even after the program ends
2.process large files without using much memory
3.Automate task like reading and saving files
4.to manage the data flow between program and the file stored in
5.to insure safty and efency in data handling

Action
creating,opening,reading,writing,closing

types of files
.txt, .csv,.json, excel

Syntax of open function - open("filepath","mode")
#modes in which you want to open the file - read(r), write(w), append(a), create(x)
default mode is read


file_data = open("data.txt","r")
#print(file_data.read()) #to read the entire file
#print(file_data.readline())#to read a single line
print(file_data.readlines())#to get data in a list
#handling exceptions in file
try:
    file1 = open("data.txt","r")
    data = file1.read()
except:
    print("file not exist")
finally:
    file1.close()
    print(file_data.readline())#to read a single line

print(file_data.read())

#checking file properties
file_data = open("data.txt","r")
print("filename: ",file_data.name)
print("mode: ",file_data.mode)
print("is_closed Status: ",file_data.closed)

#writing on a file
#case1: for existing file - overrides the content of the file
file_data = open("data.txt","w")
file_data.write("Hello World, this is python")
print("file written successfully")
#write to a file using "with open method"
with open("data.txt","w") as file_data:
    file_data.write("hi \n")
    print(" successfully")

#write on a non existing file
with open("data2.txt","w") as file_data:
    file_data.write("hi \n")
    file_data.write("hello \n")

#mode accetable for existing file - read, append, write
#mode acceptable for non excepting file - write,append,

#create mode in files
with open("data3.txt","x") as file_data:
    file_data.write("Rachana")
 """
#append mode method in files
with open("C:\\Users\\RACHANA\\OneDrive\\Desktop\\New Text Document.txt","a") as file_data:
    file_data.write("Rachana")