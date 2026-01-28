import score_analyzer_functions_abassy

num_of_scores = int(input("please type in how many test scores you want to enter."))

for i in range(num_of_scores):
    name = input("what is the students name?")
    numberGrade = int(input("what is the students number grade?"))
    letterGrade = score_analyzer_functions_abassy.score_analyzer(numberGrade)
    print(score_analyzer_functions_abassy.studentrecords(name,numberGrade,letterGrade))
    