try:
    # Open existing file in read mode
    f = open("student.txt", "r")

    # Display file name and mode
    print("File Name:", f.name)
    print("File Mode:", f.mode)

    # 1. read()
    print("\n--- Using read() ---")
    f.seek(0)
    print(f.read())

    # 2. readline()
    print("\n--- Using readline() ---")
    f.seek(0)
    print(f.readline())

    # 3. readlines()
    print("\n--- Using readlines() ---")
    f.seek(0)
    print(f.readlines())

    # 4. tell()
    print("\n--- Using tell() ---")
    print("Current Position:", f.tell())

    # 5. seek()
    print("\n--- Using seek() ---")
    f.seek(0)
    print("Position after seek:", f.tell())
    print("File Content:", f.read())

except FileNotFoundError:
    print("Error: File does not exist.")

except PermissionError:
    print("Error: Permission denied.")

except Exception as e:
    print("Error:", e)

else:
    print("\nFile operations completed successfully.")

finally:
    try:
        f.close()
        print("File closed successfully.")
    except NameError:
        print("File was not opened.")