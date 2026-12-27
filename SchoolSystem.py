#Course choosing system with functions
#School selection(SHS)
#Home economics, General Arts, Science
#Core subjects and Electives selection


#ID
firstname=input("Firstname: ")
surname=input("Surname: ")
othernames=input("Othernames: ")
gender=input("Gender(M=male/F=female): ")
print("The following procedure will enable you to select a school")
while True:
    prompt1="The schools available are\n\t-Pope John SHS\n\t-Ghanass SHS\n\t-New Juaben SHS"
    prompt1+="\nEnter the school of your choice: "
    schoolSelection=input(prompt1)
    
    
    def core_subjects():                                  #function definition for reusability of core subjects across all programs
        """This prints out core subjects"""
        core_subjects=['English','Social Studies','Core Mathematics','Integrated Science']
        for core_subject in core_subjects:
            print(f"\t-{core_subject.title()}")
    
    def science_courses():                                #function definition for reusability of a General Science electives under General Science schools
        """This prints out courses under Science program"""
        science_courses=['Chemistry','Physics','Biology']
        for science_course in science_courses:
            print(f"\t-{science_course.title()}")
    
    def art_courses():                                    #function definition for reusability of a General Arts electives under General Arts schools
        """This prints out courses under art program"""
        art_courses=['History','Government','Elective Mathematics']
        for art_course in art_courses:
            print(f"\t-{art_course.title()}")
    
    def home_econs_courses():                             #function definition for reusability of a Home Economics electives under Home Economics schools
        """This prints out courses under home econs program"""
        home_econs_courses=['Clothing and Textile','Food','French']
        for home_econs_course in home_econs_courses:
            print(f"\t-{home_econs_course.title()}")

        #School registration/selection receipt below
    def receipt():
        print("\n\n_____RECEIPT_____")
        output=f"Firstname: {firstname.title()}"
        output+=f"\nSurname: {surname.title()}"
        output+=f"\nOthernames: {othernames.title()}"
        output+=f"\nGender: {gender}"
        
        output+=f"\n\nSchool: {schoolSelection}"
        output+=f"\nProgram: {programSelection}"
        print(output)
        
        print("___COURSES___")
        core_subjects()
        if programSelection=='General Science':
            science_courses()
        elif programSelection=='General Arts':
            art_courses()
        elif programSelection=='Home Economics':
            home_econs_courses()
#Programs
#Home Economics(courses)-English, Core Maths, Social Studies, Integrated Science, Clothing and Textile, Food, French
#Science(courses)-English, Core Maths, Social Studies, Integrated Science, Chemistry, Physics, Biology
#General Arts(courses)-English, Core Maths, Social Studies, Integrated Science, Elective Maths, History, Government

#In the conditional block below, functions are called when they are to be used under certain conditions specific to certain options below.
    if schoolSelection=='Pope John SHS':
        while True:
            prompt2=f"The Programs available in {schoolSelection} are\n\tGeneral Science\n\tGeneral Arts\n\tHome Economics"
            prompt2+="\nEnter the program of your choice: "
            programSelection=input(prompt2)
            print(f"These are all the courses under {programSelection}")
            print(f"Below are Core Subjects offered by {programSelection}")
            core_subjects()
            print(f"Below are Elective Subjects offered by {programSelection}")
            if programSelection=='General Science':
                science_courses()
                receipt()
            elif programSelection=='General Arts':
                art_courses()
                receipt()
            elif programSelection=='Home Economics':
                home_econs_courses()
                receipt()
            else:
                print("Invalid Program Selection")
                continue
                break
            break
    
    elif schoolSelection=='Ghanass SHS':
        while True:
            prompt2=f"The Programs available in {schoolSelection} are\n\tGeneral Science\n\tGeneral Arts"
            prompt2+="\nEnter the program of your choice: "
            programSelection=input(prompt2)
            print(f"These are all the courses under {programSelection}")
            print(f"Below are Core Subjects offered by {programSelection}")
            core_subjects()
            print(f"Below are Elective Subjects offered by {programSelection}")
            if programSelection=='General Science':
                science_courses()
                receipt()
            elif programSelection=='General Arts':
                art_courses()
                receipt()
            elif programSelection=='Home Economics':
               print(f"{programSelection} is not offered in {schoolSelection}")
            else:
                print("Invalid Program Selection")
                continue
                break
            break
    
    elif schoolSelection=='New Juaben SHS':
        while True:
            prompt2=f"The Programs available in {schoolSelection} are\n\tHome Economics\n\tGeneral Arts"
            prompt2+="\nEnter the program of your choice: "
            programSelection=input(prompt2)
            print(f"These are all the courses under {programSelection}")
            print(f"Below are Core Subjects offered by {programSelection}")
            core_subjects()
            print(f"Below are Elective Subjects offered by {programSelection}")
            if programSelection=='General Science':
                print(f"{programSelection} is not offered in {schoolSelection}")
            elif programSelection=='General Arts':
                art_courses()
                receipt()
            elif programSelection=='Home Economics':
                home_econs_courses()
                receipt()
            else:
                print("Invalid Program Selection")
                continue
                break
            break
    else:
        print("Invalid School Selection")
        continue
    break




#Receipt done...
#School validation done
#Program validation done

#Unavailable programs not offered in various schools should have a continue statement 
#to select program again instead of generate an unuseful receipt to the user.

    


    