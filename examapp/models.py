from django.db import models


# =========================================================
# TEACHER MODEL
# =========================================================

class Teacher(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    password = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.name


# =========================================================
# STUDENT MODEL
# =========================================================

class Student(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    password = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.name


# =========================================================
# SUBJECT MODEL
# =========================================================

class Subject(models.Model):

    subject_name = models.CharField(max_length=100)

    created_by = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.subject_name


# =========================================================
# QUESTION MODEL
# =========================================================

class Question(models.Model):

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    question_text = models.TextField()

    option1 = models.CharField(max_length=200)

    option2 = models.CharField(max_length=200)

    option3 = models.CharField(max_length=200)

    option4 = models.CharField(max_length=200)

    correct_answer = models.CharField(max_length=200)

    created_by = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.question_text


# =========================================================
# RESULT MODEL
# =========================================================

class Result(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    total_questions = models.IntegerField()

    correct_answers = models.IntegerField()

    wrong_answers = models.IntegerField()

    score = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.student.name
    
# =========================================================
# QUESTION MODEL
# =========================================================

class Question(models.Model):

    subject = models.ForeignKey(

        Subject,

        on_delete=models.CASCADE
    )

    question_text = models.TextField()

    option1 = models.CharField(
        max_length=200
    )

    option2 = models.CharField(
        max_length=200
    )

    option3 = models.CharField(
        max_length=200
    )

    option4 = models.CharField(
        max_length=200
    )

    correct_answer = models.CharField(
        max_length=200
    )

    def __str__(self):

        return self.question_text