file = open("sample.txt", "w");
file.write("Hello! this is my first file in python");
file.close();

file = open("sample.txt", "r"); 
content = file.read(); 
print(content); 
file.close();