# import json
#
# class QuizBuilder:
#     def who_is_using(self):
#         who_is_it = input("Who is using this: Teacher(t) Student(s): ")
#         if who_is_it == "Teacher":
#             how_many_questions = int(input("How many questions do you have?: "))
#             for i in range(how_many_questions):
#                 question = input("Question, please input answer: ")
#                 answer = input("Answer: ")
#                 with open("answers_and_questions.json", "w") as answers_file:
#                     answers_file.write(json.dumps({"question": question, "answer": answer}))
#         elif who_is_it == "Student":
#             for i in range(self.how_many_questions):
#                 question = input("Question: ")
#

# first attempt ^^^^

# lets you use json in program
import json
# this lets the computer talk to the system in a way ^-^
import os

# holding everything for da quiz
class QuizBuilder:

    # this func focuses on who is using the program
    def who_is_using(self):
        # input to the user. strip gets rid of all spaces, lower makes everything lowercase
        who_is_it = input("Who is using this: Teacher(t) Student(s): ").strip().lower()

        # if user input is t or teacher
        if who_is_it in ["teacher", "t"]:
            # go to the teacher mode function
            self.teacher_mode()
        # if input is either student of s
        elif who_is_it in ["student", "s"]:
            # go to the student mode function
            self.student_mode()
        # anything else
        else:
            # display this
            print("Invalid option!")

    # function focuses on the teacher perspective
    def teacher_mode(self):
        # asks how many questions to put
        how_many_questions = int(input("How many questions do you have?: "))

        # list made empty
        questions_list = []

        # for as many numbers in how_many_questions, it loops that amount of times
        for i in range(how_many_questions):
            # asks how many questions. {i+1} makes it so each loop, it says question number its on
            question = input(f"Enter question {i+1}: ")
            # asks for the answer
            answer = input("Enter answer: ")

            # appends the question and answer in the empty lists in a dictionary
            questions_list.append({
                "question": question,
                "answer": answer
            })

        # opens a json file as a write
        with open("answers_and_questions.json", "w") as answers:
            # puts questions list and the answers in together
            json.dump(questions_list, answers, indent=4)

        # displays this
        print("Questions saved!\n")

    # this func works on the student perspective
    def student_mode(self):
        # if the path of answers_and_questions.json does not exist
        if not os.path.exists("answers_and_questions.json"):
            # display this
            print("There are no questions available yet!")
            # return nothing
            return

        # tries to open the file
        try:
            # opens the file as a read
            with open("answers_and_questions.json", "r") as answers:
                # sets the answers to questions_list
                questions_list = json.load(answers)

        # if try doesn't work, throw an error
        except json.JSONDecodeError:
            # display
            print("There are no questions available yet!")
            # return nothing
            return

        # if nothing is in the questions_list
        if not questions_list:
            # display this
            print("There are no questions available yet!")
            # return nothing
            return

        # set score to 0
        score = 0

        # for the item in questions_list
        for item in questions_list:
            # let student answer the question
            student_answer = input(item["question"] + " ")

            # if the student answer, which is removed of capitals and spaces is the answer also stripped and lower
            if student_answer.strip().lower() == item["answer"].strip().lower():
                # display
                print("Correct!\n")
                # add one to score
                score += 1
            # if not right
            else:
                # display
                print(f"Incorrect! The correct answer was: {item['answer']}\n")

        # display once loop is over
        print(f"Quiz complete! You scored {score}/{len(questions_list)}.")

# call the class and who is using it!!
QuizBuilder().who_is_using()