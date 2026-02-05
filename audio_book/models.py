from django.db import models

class Subject(models.Model):
    subject = models.CharField(max_length=50)

    def __str__(self):
        return self.subject


class Grade(models.Model):
    grade_number = models.CharField(max_length=20)
    number_people = models.IntegerField()

    def __str__(self):
        return self.grade_number


class Book(models.Model):
    title = models.CharField(max_length=200)
    grade_number = models.ForeignKey(Grade, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.title


class Audio(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    audio_file = models.FileField(upload_to='media/')

    def __str__(self):
        return self.book.title if self.book else f"Audio {self.id}"


class Teacher(models.Model):
    name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade= models.ForeignKey(Grade, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} {self.last_name}"