#Open the file in read mode
file_read = open('CricketICC.txt', 'r')
print("File in read mode")
print(file_read.read())
file_read.close()

#Open the file in read mode
file_write = open('CricketICC.txt', 'w')
#write in the file
file_write.write(" File in write mode ....")
file_write.write("Cricket is Amazing, because it is my favourite sport.")
file_write.close()

#Open the file in append mode
file_append = open('CricketICC.txt', 'a')
#append in the file
file_append.write("\n File in append mode....")
file_append.write("Cricket is Amazing, because it is my favourite sport.")
file_append.close()