try:
    filename = input("Enter file name:")
    data = input("Enter text:")
    if filename == "":
        raise Exception("file name cannot be empty")
    f = open(filename, "w")
    f.write(data)
    print("Data written successfully")
except Exception as e:
    print("Error:", e)
finally:
    try:
        f.close()
        print("File closed")
    except:
        print("file mot created")