def score_analyzer(numgrade):
    if numgrade>=90:
        return "A"
    elif numgrade>=80:
         return "B"
    elif numgrade>=70:
         return "C"
    else:
         return "F"

def studentrecords(names,numGrade,letterGrade):
    values = [names,numGrade,letterGrade]
    
    return values