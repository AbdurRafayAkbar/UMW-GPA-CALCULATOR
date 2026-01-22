from django.shortcuts import render

def calculate_gpa(request):
    gpa=None
    sub_cred=0
    total_credits=0
    if request.method=="POST":
        sub_marks=request.POST.getlist("marks[]")
        credit_hours=request.POST.getlist("credits[]")
        for marks,cre_hours in zip(sub_marks,credit_hours):
            if marks == "" or cre_hours == "":
                continue
            marks=int(marks)
            cre_hours=int(cre_hours)
            if marks >= 85:
                grade_point = 4.00
            elif marks == 84:
                grade_point = 3.94
            elif marks == 83:
                grade_point = 3.87
            elif marks == 82:
                grade_point = 3.80
            elif marks == 81:
                grade_point = 3.74
            elif marks == 80:
                grade_point = 3.67
            elif marks == 79:
                grade_point = 3.60
            elif marks == 78:
                grade_point = 3.54
            elif marks == 77:
                grade_point = 3.47
            elif marks == 76:
                grade_point = 3.40
            elif marks == 75:
                grade_point = 3.34
            elif marks == 74:
                grade_point = 3.27
            elif marks == 73:
                grade_point = 3.20
            elif marks == 72:
                grade_point = 3.14
            elif marks == 71:
                grade_point = 3.07
            elif marks == 70:
                grade_point = 3.00
            elif marks == 69:
                grade_point = 2.95
            elif marks == 68:
                grade_point = 2.90
            elif marks == 67:
                grade_point = 2.85
            elif marks == 66:
                grade_point = 2.80
            elif marks == 65:
                grade_point = 2.75
            elif marks == 64:
                grade_point = 2.70
            elif marks == 63:
                grade_point = 2.65
            elif marks == 62:
                grade_point = 2.60
            elif marks == 61:
                grade_point = 2.55
            elif marks == 60:
                grade_point = 2.50
            elif marks == 59:
                grade_point = 2.40
            elif marks == 58:
                grade_point = 2.30
            elif marks == 57:
                grade_point = 2.20
            elif marks == 56:
                grade_point = 2.10
            elif marks == 55:
                grade_point = 2.00
            elif marks == 54:
                grade_point = 1.90
            elif marks == 53:
                grade_point = 1.80
            elif marks == 52:
                grade_point = 1.70
            elif marks == 51:
                grade_point = 1.60
            elif marks == 50:
                grade_point = 1.50
            else:
                grade_point = 0.00
            sub_cred += grade_point*cre_hours
            total_credits += cre_hours
            if total_credits > 0:
                gpa=round(sub_cred/total_credits,2)
    return render(request,"index.html",{
            "gpa":gpa}
            )
    
