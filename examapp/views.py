import re

from django.shortcuts import render, redirect

from django.http import HttpResponse

from .models import *


# =========================================================
# HOME PAGE
# =========================================================

def HomePage(request):

    return render(
        request,
        'home.html'
    )
# =========================================================
# STUDENT REGISTER
# =========================================================

def StudentRegister(request):

    if request.method == "POST":

        # SAFE INPUTS

        name = request.POST.get(
            'name',
            ''
        ).strip()

        email = request.POST.get(
            'email',
            ''
        ).strip().lower()

        password = request.POST.get(
            'password',
            ''
        ).strip()


        # ======================================
        # NAME VALIDATION
        # ======================================

        if not name:

            return render(

                request,

                'student/student_register.html',

                {

                    'error': 'Name Cannot Be Empty',

                    'name': name,

                    'email': email
                }
            )


        # ONLY LETTERS + SPACE

        if not re.match(

            r'^[A-Za-z ]+$',

            name
        ):

            return render(

                request,

                'student/student_register.html',

                {

                    'error': 'Name Cannot Contain Numbers Or Special Characters',

                    'name': name,

                    'email': email
                }
            )


        # NAME LENGTH

        if len(name) < 3:

            return render(

                request,

                'student/student_register.html',

                {

                    'error': 'Name Too Short',

                    'name': name,

                    'email': email
                }
            )


        # ======================================
        # EMAIL VALIDATION
        # ======================================

        email_pattern = r'^[a-zA-Z][a-zA-Z0-9._%+-]*@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'


        if not re.match(

            email_pattern,

            email
        ):

            return render(

                request,

                'student/student_register.html',

                {

                    'error': 'Enter Valid Email Address',

                    'name': name,

                    'email': email
                }
            )


        # EMAIL EXISTS

        if Student.objects.filter(

            email=email

        ).exists():

            return render(

                request,

                'student/student_register.html',

                {

                    'error': 'Email Already Registered',

                    'name': name,

                    'email': email
                }
            )


        # ======================================
        # PASSWORD VALIDATION
        # ======================================

        # LENGTH

        if len(password) < 8 or len(password) > 12:

            return render(

                request,

                'student/student_register.html',

                {

                    'error': 'Password Must Be 8 To 12 Characters',

                    'name': name,

                    'email': email
                }
            )


        # SPACE CHECK

        if ' ' in password:

            return render(

                request,

                'student/student_register.html',

                {

                    'error': 'Password Cannot Contain Spaces',

                    'name': name,

                    'email': email
                }
            )


        # CAPITAL LETTER

        if not re.search(

            r'[A-Z]',

            password
        ):

            return render(

                request,

                'student/student_register.html',

                {

                    'error': 'Password Must Contain One Capital Letter',

                    'name': name,

                    'email': email
                }
            )


        # NUMBER

        if not re.search(

            r'[0-9]',

            password
        ):

            return render(

                request,

                'student/student_register.html',

                {

                    'error': 'Password Must Contain One Number',

                    'name': name,

                    'email': email
                }
            )


        # SPECIAL CHARACTER

        if not re.search(

            r'[!@#$%^&*()]',

            password
        ):

            return render(

                request,

                'student/student_register.html',

                {

                    'error': 'Password Must Contain One Special Character',

                    'name': name,

                    'email': email
                }
            )


        # ======================================
        # SAVE STUDENT
        # ======================================

        Student.objects.create(

            name=name,

            email=email,

            password=password
        )


        return redirect(

            '/student/login/'
        )


    return render(

        request,

        'student/student_register.html'
    )
# =========================================================
# STUDENT LOGIN
# =========================================================

def StudentLogin(request):

    if request.method == "POST":

        email = request.POST.get('email')

        password = request.POST.get('password')

        try:

            student = Student.objects.get(

                email=email,

                password=password
            )

            # SESSION
            request.session['student_id'] = student.id

            request.session['student_name'] = student.name

            return redirect('/student/dashboard/')

        except:

            return render(
                request,
                'student/student_login.html',
                {
                    'error': 'Invalid Email or Password'
                }
            )

    return render(
        request,
        'student/student_login.html'
    )



# =========================================================
# STUDENT DASHBOARD
# =========================================================

def StudentDashboard(request):

    if not request.session.get('student_id'):

        return redirect('/student/login/')

    subjects = Subject.objects.all()

    return render(
        request,
        'student/student_dashboard.html',
        {
            'subjects': subjects
        }
    )


# =========================================================
# TEACHER REGISTER
# =========================================================

def TeacherRegister(request):

    if request.method == "POST":

        name = request.POST.get(
            'name',
            ''
        ).strip()

        email = request.POST.get(
            'email',
            ''
        ).strip().lower()

        password = request.POST.get(
            'password',
            ''
        ).strip()


        # ======================================
        # NAME VALIDATION
        # ======================================

        if name == '':

            return render(

                request,

                'teacher/teacher_register.html',

                {

                    'error': 'Name Cannot Be Empty',

                    'name': name,

                    'email': email
                }
            )


        # ONLY LETTERS

        if not re.match(

            r'^[A-Za-z ]+$',

            name
        ):

            return render(

                request,

                'teacher/teacher_register.html',

                {

                    'error': 'Only Letters Allowed In Name',

                    'name': name,

                    'email': email
                }
            )


        # ======================================
        # EMAIL VALIDATION
        # ======================================

        email_pattern = r'^[a-zA-Z][a-zA-Z0-9._%+-]*@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'


        if not re.match(

            email_pattern,

            email
        ):

            return render(

                request,

                'teacher/teacher_register.html',

                {

                    'error': 'Enter Valid Email Address',

                    'name': name,

                    'email': email
                }
            )


        # EMAIL EXISTS

        if Teacher.objects.filter(

            email=email

        ).exists():

            return render(

                request,

                'teacher/teacher_register.html',

                {

                    'error': 'Email Already Registered',

                    'name': name,

                    'email': email
                }
            )


        # ======================================
        # PASSWORD VALIDATION
        # ======================================

        if len(password) < 8:

            return render(

                request,

                'teacher/teacher_register.html',

                {

                    'error': 'Password Must Be Minimum 8 Characters',

                    'name': name,

                    'email': email
                }
            )


        if ' ' in password:

            return render(

                request,

                'teacher/teacher_register.html',

                {

                    'error': 'Password Cannot Contain Spaces',

                    'name': name,

                    'email': email
                }
            )


        if not re.search(

            r'[A-Z]',

            password
        ):

            return render(

                request,

                'teacher/teacher_register.html',

                {

                    'error': 'Password Must Contain One Capital Letter',

                    'name': name,

                    'email': email
                }
            )


        if not re.search(

            r'[0-9]',

            password
        ):

            return render(

                request,

                'teacher/teacher_register.html',

                {

                    'error': 'Password Must Contain One Number',

                    'name': name,

                    'email': email
                }
            )


        # ======================================
        # SAVE TEACHER
        # ======================================

        Teacher.objects.create(

            name=name,

            email=email,

            password=password
        )


        return redirect(

            '/teacher/login/'
        )


    return render(

        request,

        'teacher/teacher_register.html'
    )
# =========================================================
# TEACHER LOGIN
# =========================================================

def TeacherLogin(request):

    if request.method == "POST":

        email = request.POST.get('email')

        password = request.POST.get('password')

        try:

            teacher = Teacher.objects.get(

                email=email,

                password=password
            )

            # SESSION
            request.session['teacher_id'] = teacher.id

            request.session['teacher_name'] = teacher.name

            return redirect('/teacher/dashboard/')

        except:

            return render(
                request,
                'teacher/teacher_login.html',
                {
                    'error': 'Invalid Email or Password'
                }
            )

    return render(
        request,
        'teacher/teacher_login.html'
    )


# =========================================================
# TEACHER DASHBOARD
# =========================================================

def TeacherDashboard(request):

    if not request.session.get('teacher_id'):

        return redirect('/teacher/login/')

    teacher_id = request.session.get('teacher_id')

    teacher = Teacher.objects.get(id=teacher_id)

    subjects = Subject.objects.filter(

        created_by=teacher

    )

    return render(
        request,
        'teacher/teacher_dashboard.html',
        {
            'subjects': subjects
        }
    )
# =========================================================
# CREATE SUBJECT
# =========================================================

def create_subject(request):

    if not request.session.get('teacher_id'):

        return redirect('/teacher/login/')

    if request.method == "POST":

        subject_name = request.POST.get('subject_name')

        teacher_id = request.session.get('teacher_id')

        teacher = Teacher.objects.get(id=teacher_id)

        Subject.objects.create(

            subject_name=subject_name,

            created_by=teacher
        )

        return redirect('/teacher/dashboard/')

    return render(
        request,
        'teacher/create_subject.html'
    )

# =========================================================
# START TEST
# =========================================================

def start_test(request, id):

    if not request.session.get('student_id'):

        return redirect('/student/login/')

    subject = Subject.objects.get(id=id)

    questions = Question.objects.filter(

        subject=subject
    )

    return render(
        request,
        'student/start_test.html',
        {
            'subject': subject,
            'questions': questions
        }
    )

# =========================================================
# SUBMIT TEST
# =========================================================

def submit_test(request, id):

    if not request.session.get('student_id'):

        return redirect('/student/login/')

    if request.method == "POST":

        student_id = request.session.get('student_id')

        student = Student.objects.get(id=student_id)

        subject = Subject.objects.get(id=id)

        questions = Question.objects.filter(
            subject=subject
        )

        total_questions = questions.count()

        correct_answers = 0

        wrong_answers = 0


        # ==========================================
        # CHECK ANSWERS
        # ==========================================

        for question in questions:

            selected_answer = request.POST.get(
                str(question.id)
            )

            if selected_answer == question.correct_answer:

                correct_answers += 1

            else:

                wrong_answers += 1


        # ==========================================
        # SCORE
        # ==========================================

        if total_questions > 0:

            score = int(
                (correct_answers / total_questions) * 100
            )

        else:

            score = 0


        # ==========================================
        # SAVE RESULT
        # ==========================================

        Result.objects.create(

            student=student,

            subject=subject,

            total_questions=total_questions,

            correct_answers=correct_answers,

            wrong_answers=wrong_answers,

            score=score
        )


        # ==========================================
        # SHOW RESULT PAGE
        # ==========================================

        return render(

            request,

            'student/result.html',

            {

                'subject': subject,

                'score': score,

                'correct_answers': correct_answers,

                'wrong_answers': wrong_answers,

                'total_questions': total_questions
            }
        )


    return redirect('/student/dashboard/')


# =========================================================
# RESULT HISTORY
# =========================================================

def result_history(request):

    if not request.session.get('student_id'):

        return redirect('/student/login/')


    student_id = request.session.get(
        'student_id'
    )

    student = Student.objects.get(
        id=student_id
    )


    results = Result.objects.filter(
        student=student
    ).order_by('-id')


    context = {

        'results': results
    }

    return render(

        request,

        'student/result_history.html',

        context
    )
# =========================================================
# VIEW QUESTIONS
# =========================================================

def view_questions(request):

    if not request.session.get('teacher_id'):

        return redirect('/teacher/login/')


    subjects = Subject.objects.all()

    questions = Question.objects.all()


    # ==========================================
    # SUBJECT FILTER
    # ==========================================

    subject_id = request.GET.get(
        'subject'
    )

    if subject_id:

        questions = Question.objects.filter(

            subject_id=subject_id
        )


    context = {

        'questions': questions,

        'subjects': subjects
    }


    return render(

        request,

        'teacher/view_questions.html',

        context
    )

# =========================================================
# CREATE QUESTION
# =========================================================

def create_question(request):

    # LOGIN CHECK

    if not request.session.get('teacher_id'):

        return redirect('/teacher/login/')


    subjects = Subject.objects.all()


    # ==========================================
    # FORM SUBMIT
    # ==========================================

    if request.method == "POST":

        subject_id = request.POST.get(
            'subject'
        )

        question_text = request.POST.get(
            'question'
        )

        option1 = request.POST.get(
            'option1'
        )

        option2 = request.POST.get(
            'option2'
        )

        option3 = request.POST.get(
            'option3'
        )

        option4 = request.POST.get(
            'option4'
        )

        correct_answer = request.POST.get(
            'correct_answer'
        )


        subject = Subject.objects.get(
            id=subject_id
        )


        Question.objects.create(

            subject=subject,

            question_text=question_text,

            option1=option1,

            option2=option2,

            option3=option3,

            option4=option4,

            correct_answer=correct_answer
        )


        return redirect(
            '/view-questions/'
        )


    context = {

        'subjects': subjects
    }

    return render(

        request,

        'teacher/create_question.html',

        context
    )

# =========================================================
# EDIT QUESTION
# =========================================================

def edit_question(request, id):

    if not request.session.get('teacher_id'):

        return redirect('/teacher/login/')


    question = Question.objects.get(
        id=id
    )

    subjects = Subject.objects.all()


    # ==========================================
    # UPDATE
    # ==========================================

    if request.method == "POST":

        subject_id = request.POST.get(
            'subject'
        )

        question.question_text = request.POST.get(
            'question'
        )

        question.option1 = request.POST.get(
            'option1'
        )

        question.option2 = request.POST.get(
            'option2'
        )

        question.option3 = request.POST.get(
            'option3'
        )

        question.option4 = request.POST.get(
            'option4'
        )

        question.correct_answer = request.POST.get(
            'correct_answer'
        )


        # SUBJECT UPDATE

        question.subject = Subject.objects.get(
            id=subject_id
        )


        question.save()


        return redirect(
            '/view-questions/'
        )


    context = {

        'question': question,

        'subjects': subjects
    }


    return render(

        request,

        'teacher/edit_question.html',

        context
    )



# =========================================================
# DELETE QUESTION
# =========================================================

def delete_question(request, id):

    if not request.session.get('teacher_id'):

        return redirect('/teacher/login/')


    question = Question.objects.get(
        id=id
    )

    question.delete()


    return redirect(
        '/view-questions/'
    )

# ======================================
# LOGOUT
# ======================================

def Logout(request):

    request.session.flush()

    return redirect('/')