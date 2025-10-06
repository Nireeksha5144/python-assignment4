try:
     file1=open("sample.txt","r")
     lines=file1.read()
     print(lines)
     file1.close()
except FileNotFoundError:
      print(" The file sample.txt not found")

