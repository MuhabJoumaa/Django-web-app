from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import Participants, Subjects, Teachers, ProgessRecordBook, Feedbacks


class ParticipantsModelTest(TestCase):
    def setUp(self):
        self.participant = Participants.objects.create(
            ParticipateID=1,
            Firstname="Maria",
            Lastname="Monina",
            Email="maria@gmail.com",
            Password="password123"
        )

    def test_participant_creation(self):
        self.assertEqual(self.participant.ParticipateID, 1)
        self.assertEqual(self.participant.Firstname, "Maria")
        self.assertEqual(self.participant.Lastname, "Monina")
        self.assertEqual(self.participant.Email, "maria@gmail.com")
        self.assertEqual(self.participant.Password, "password123")

    def test_participant_email_validation(self):
        with self.assertRaises(ValidationError):
            participant_with_invalid_email = Participants(
                ParticipateID=2,
                Firstname="Maria",
                Lastname="Monina",
                Email="mariagmail.com",
                Password="password123"
            )
            participant_with_invalid_email.full_clean()


class SubjectsModelTest(TestCase):
    def setUp(self):
        self.participant = Participants.objects.create(
            ParticipateID=1,
            Firstname="Maria",
            Lastname="Monina",
            Email="maria@gmail.com",
            Password="password123"
        )
        self.subject = Subjects.objects.create(
            ParticipateID=self.participant,
            SubjectCode=122,
            SubjectName="Mathematics"
        )

    def test_subject_creation(self):
        self.assertEqual(self.subject.ParticipateID, self.participant)
        self.assertEqual(self.subject.SubjectCode, 122)
        self.assertEqual(self.subject.SubjectName, "Mathematics")

    def test_subject_name_max_length(self):
        with self.assertRaises(ValidationError):
            subject_with_invalid_name = Subjects(
                ParticipateID=self.participant,
                SubjectCode=123,
                SubjectName="a" * 21
            )
            subject_with_invalid_name.full_clean()


class TeachersModelTest(TestCase):
    def setUp(self):
        self.participant = Participants.objects.create(
            ParticipateID=1,
            Firstname="Maria",
            Lastname="Monina",
            Email="maria@gmail.com",
            Password="password123"
        )
        self.subject = Subjects.objects.create(
            ParticipateID=self.participant,
            SubjectCode=122,
            SubjectName="Mathematics"
        )
        self.teacher = Teachers.objects.create(
            TeacherID=1,
            ParticipateID=self.participant,
            SubjectCode=self.subject,
            Firstname="John",
            Lastname="Smith",
            Email="john@gmail.com",
            Password="password123"
        )

    def test_teacher_creation(self):
        self.assertEqual(self.teacher.TeacherID, 1)
        self.assertEqual(self.teacher.Firstname, "John")
        self.assertEqual(self.teacher.Lastname, "Smith")
        self.assertEqual(self.teacher.Email, "john@gmail.com")
        self.assertEqual(self.teacher.Password, "password123")

    def test_teacher_foreign_key_relationships(self):
        self.assertEqual(self.teacher.ParticipateID, self.participant)
        self.assertEqual(self.teacher.SubjectCode, self.subject)


class ProgressRecordBookModelTest(TestCase):
    def setUp(self):
        self.participant = Participants.objects.create(
            ParticipateID=1,
            Firstname="Maria",
            Lastname="Monina",
            Email="maria@gmail.com",
            Password="password123"
        )
        self.subject = Subjects.objects.create(
            ParticipateID=self.participant,
            SubjectCode=101,
            SubjectName="Mathematics"
        )
        self.teacher = Teachers.objects.create(
            TeacherID=1,
            ParticipateID=self.participant,
            SubjectCode=self.subject,
            Firstname="John",
            Lastname="Smith",
            Email="john@gmail.com",
            Password="password123"
        )
        self.progress_record_book = ProgessRecordBook.objects.create(
            ParticipateID=self.participant,
            TeacherID=self.teacher,
            SubjectCode=self.subject,
            rating=5
        )

    def test_progress_record_book_creation(self):
        self.assertEqual(self.progress_record_book.ParticipateID, self.participant)
        self.assertEqual(self.progress_record_book.TeacherID, self.teacher)
        self.assertEqual(self.progress_record_book.SubjectCode, self.subject)
        self.assertEqual(self.progress_record_book.rating, 5)

    def test_progress_record_book_unique_together_constraint(self):
        with self.assertRaises(ValidationError):
            duplicate_progress_record_book = ProgessRecordBook(
                ParticipateID=self.participant,
                TeacherID=self.teacher,
                SubjectCode=self.subject,
                rating=4
            )
            duplicate_progress_record_book.full_clean()


class FeedbacksModelTest(TestCase):
    def setUp(self):
        self.participant = Participants.objects.create(
            ParticipateID=1,
            Firstname="Maria",
            Lastname="Monina",
            Email="maria@gmail.com",
            Password="password123"
        )
        self.feedback1 = Feedbacks.objects.create(
            ParticipateID=self.participant,
            Feedback="Very good."
        )

    def test_feedback_creation(self):
        self.assertEqual(self.feedback1.ParticipateID, self.participant)
        self.assertEqual(self.feedback1.Feedback, "Very good.")

    def test_feedback_auto_increment_id(self):
        feedback2 = Feedbacks.objects.create(
            ParticipateID=self.participant,
            Feedback="Bad."
        )
        self.assertEqual(feedback2.FeedbackID, self.feedback1.FeedbackID + 1)
