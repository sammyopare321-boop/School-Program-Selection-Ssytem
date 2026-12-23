#Course choosing system with functions
#School selection(SHS)
#Home economics, General Arts, Science
#Core subjects and Electives selection

print("The following procedure will enable you to select a school")
prompt1="The schools available are\n\t-Pope John SHS\n\t-GHanass SHS\n\t-New Juaben SHS"
prompt1+="\nEnter the school of your choice: "
schoolSelection=input(prompt1)


def core_subjects():                                  #function definition for reusability of core subjects across all programs
    """This prints out core subjects"""
    core_subjects=['English','Social Studies','Core Mathematics','Integrated Science']
    for core_subject in core_subjects:
        print(f"\t-{core_subject.title()}")
    print(f"Above are Core Subjects offered under {programSelection}")

def science_courses():                                #function definition for reusability of a General Science electives under General Science schools
    """This prints out courses under Science program"""
    science_courses=['Chemistry','Physics','Biology']
    for science_course in science_courses:
        print(f"\t-{science_course.title()}")
    print(f"Above are Elective Subjects offered by {programSelection}")

def art_courses():                                    #function definition for reusability of a General Arts electives under General Arts schools
    """This prints out courses under Science program"""
    art_courses=['History','Government','Elective Mathematics']
    for art_course in art_courses:
        print(f"\t-{art_course.title()}")
    print(f"Above are Elective Subjects offered by {programSelection}")

def home_econs_courses():                             #function definition for reusability of a Home Economics electives under Home Economics schools
    """This prints out courses under Science program"""
    home_econs_courses=['Clothing','Food','Biology']
    for home_econs_course in home_econs_courses:
        print(f"\t-{home_econs_course.title()}")
    print(f"Above are Elective Subjects offered by {programSelection}")
#Programs
#Home Economics(courses)-English, Core Maths, Social Studies, Integrated Science, Clothing and Textile, Food, French
#Science(courses)-English, Core Maths, Social Studies, Integrated Science, Chemistry, Physics, Biology
#General Arts(courses)-English, Core Maths, Social Studies, Integrated Science, Elective Maths, History, Government

#In the conditional block below, functions are called when they are to be used under certain conditions specific to certain options below.
if schoolSelection=='Pope John SHS':                                   
    prompt2=f"The Programs available in {schoolSelection} are\n\tGeneral Science\n\tGeneral Arts\n\tHome Economics"
    prompt2+="\nEnter the program of your choice: "
    programSelection=input(prompt2)
    print(f"These are all the courses under {programSelection}")
    core_subjects()
    
    if programSelection=='General Science':
        science_courses()
    elif programSelection=='General Arts':
        art_courses()
    elif programSelection=='Home Economics':
        home_econs_courses()
    else:
        print("Invalid Program Selection")

elif schoolSelection=='Ghanass SHS':
    prompt2=f"The Programs available in {schoolSelection} are\n\tGeneral Science\n\tGeneral Arts"
    prompt2+="\nEnter the program of your choice: "
    programSelection=input(prompt2)
    
    if programSelection=='General Science':
        print(f"These are all the courses under {programSelection}")
        core_subjects()
        science_courses()
    elif programSelection=='General Arts':
        print(f"These are all the courses under {programSelection}")
        core_subjects()
        art_courses()
    elif programSelection=='Home Economics':
        print(f"{programSelection} is not offered in {schoolSelection}")
    else:
        print("Invalid Program Selection")

elif schoolSelection=='New Juaben SHS':
    prompt2=f"The Programs available in {schoolSelection} are\n\tGeneral Arts\n\tHome Economics"
    prompt2+="\nEnter the program of your choice: "
    programSelection=input(prompt2)
    
    if programSelection=='General Science':
        print(f"{programSelection} is not offered in {schoolSelection}")
    elif programSelection=='General Arts':
        print(f"These are all the courses under {programSelection}")
        core_subjects()
        art_courses()
    elif programSelection=='Home Economics':
        print(f"These are all the courses under {programSelection}")
        core_subjects()
        home_econs_courses()
    else:
        print("Invalid Program Selection")

else:
    print("Invalid School Selection")


#School registration/selection receipt below
#In future updates, the code should return to the beginning if an unavailable program/Invalid response
#is chosen by the use of a continue statement in a while loop.
    