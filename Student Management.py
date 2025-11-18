names = []
math_marks = []
english_marks = []
science_marks = []

while True:
    print("-------------Enter----------------")
    print("1. Add Student")
    print("2. View Student")
    print("3. Show Topper")
    print("4. Search Student")
    print("5. Exit")
    print("-----------------------------------")


    choice = input("Enter Your Choice : ")

    if choice == "1":
        print("------Student Info------------")
        name = input("Enter Student Name : ")
        maths = int(input("Enter Math Marks : "))
        eng = int(input("Enter English Marks : "))
        sci = int(input("Enter Science Marks : "))


        names.append(name)
        math_marks.append(maths)
        english_marks.append(eng)
        science_marks.append(sci)
        print("")
        print("Student Added Sucessfully")


    elif choice == "2":
        print("--------------- Student List --------------")
        for i in range(len(names)):
            print("Name : ",names[i])
            print("Maths : ",math_marks[i])
            print("English : ",english_marks[i])
            print("Science : ",science_marks[i])
            print("Average : ",int((math_marks[i]+english_marks[i]+science_marks[i])/3))
            print("")
            if (math_marks[i]+english_marks[i]+science_marks[i])/3 >= 50:
                print("Congratulations YOu are Passed.......")
            else:
                print("Better luck Next Time. Don't loose Hope.") 

    elif choice == "3":
        if len(names) == 0:
            print("No Student Data Available . ")
        else:
            highest_avg = -1
            topper_index = -1
            for i in range(len(names)):
                avg = int((math_marks[i]+english_marks[i]+science_marks[i])/3)
                if avg > highest_avg:
                    highest_avg = avg
                    topper_index = i
            print("Topper is:", names[topper_index])
            print("Average Marks : ", highest_avg)
            print("-----------------------------------")

            

    elif choice == "4":
        search_name = input("Enter name to search : ")
        found = False
        for i in range(len(names)):
            if names[i].lower() == search_name.lower():
                print("---------Student Record ------------")

                print("Name : ", names[i])
                print("Maths : ",math_marks[i])
                print("English : ", english_marks[i])
                print("Science : ", science_marks[i])
                print("Average : " ,int((math_marks[i]+english_marks[i]+science_marks[i])/3))
                found = True
                break
        if not found:
            print("Student not Found . ")

    elif choice == "5":
        print("Exiting from the program. Thank You for your time. Goodbye....")
        break
    else:
        print("Invalid Choice. Please Enter Number between 1-5. Thank You.")



