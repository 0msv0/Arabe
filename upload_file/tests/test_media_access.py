from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from accounts.models import User
from category.models import Category
from common.startup_functions import insert_initial_data
from contract.models.ready_contract import ReadyContract, ReadyContractInstance
from learning.models import Course, Episode, EnrollmentCourse
from upload_file.utils import user_has_media_access, set_media_access
from upload_file.models import FileAccess, UploadFile


class TestFileAccess(TestCase):
    def setUp(self):
        insert_initial_data()
        self.user1 = User.objects.create_user(phone='09111111111', password='password')
        self.user2 = User.objects.create_user(phone='09222222222', password='password')
        self.user3 = User.objects.create_user(phone='09333333333', password='password')

        self.file1 = UploadFile.objects.create(owner=self.user1, settings={'type': 'public', 'model': 'course'})
        # user1 has access to file1
        set_media_access(user=self.user1, file=self.file1, expiration=timezone.now() + timedelta(days=1))
        # user2 has expired access to file1
        set_media_access(user=self.user2, file=self.file1, expiration=timezone.now() - timedelta(days=1))
        # user3 has access on file3 for all time...(null expirations..)
        self.file3 = UploadFile.objects.create(owner=self.user3, settings={'type': 'privet', 'model': 'episode'})
        
        self.file4 = UploadFile.objects.create(owner=self.user3, settings={'type': 'privet', 'model': 'ready_contract'})
        self.file5 = UploadFile.objects.create(owner=self.user3, settings={'type': 'privet', 'model': 'ready_contract'})

        # no one has access to file2
        self.file2 = UploadFile.objects.create(owner=self.user2, settings={'type': 'public', 'model': 'user'})

        # create category
        category = Category.objects.create(
            title='Exercise',
            description='Exercise is good for health',
            created_by=self.user1,
            type=['learning'],
        )

        # create course
        course = Course.objects.create(
            title='Exercise',
            fee=2000,
            type='text',
            description='exercise course',
            banner=self.file1,
            is_active=True,
            created_by=self.user1
        )
        course.category.add(category)

        # create episode
        episode = Episode.objects.create(
            title='Exercise',
            file=self.file3,
            is_free=False,
            text='test text',
            description='exercise course',
            number=2,
            downloadable=True,
            created_by=self.user1
        )
        course.episode.add(episode)
        EnrollmentCourse.objects.create(
            client=self.user3,
            course=course,
            fee=1000
        )

        ready_contract = ReadyContract.objects.create(
            title='Exercise',
            pdf_file=self.file4,
            word_file=self.file5,
            is_active=True,
            price=10000,
            description='exercise course',
            created_by=self.user1
        )
        ReadyContractInstance.objects.create(
            client=self.user3,
            ready_contract=ready_contract,
        )

    def test_has_access(self):
        self.assertEqual(user_has_media_access(self.user1, self.file1), True)

    def test_has_access2(self):
        self.assertEqual(user_has_media_access(self.user3, self.file3), True)

    def test_has_access3(self):
        self.assertEqual(user_has_media_access(self.user3, self.file4), True)
        self.assertEqual(user_has_media_access(self.user3, self.file5), True)

    def test_dont_have_access(self):
        self.assertEqual(user_has_media_access(self.user2, self.file2), False)

    def test_expired_access(self):
        self.assertEqual(user_has_media_access(self.user2, self.file1), False)

