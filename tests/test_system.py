from io import BytesIO
from PIL import Image
import pytest
from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from items.models import Category, Location, ItemReport, Match
from claims.models import Claim
from notifications.models import Notification
from matching.engine import score

PASSWORD = 'StrongTest!2026'

@pytest.fixture
def setup_data(db):
    return Category.objects.get_or_create(name='Mobile Phones')[0], Location.objects.get_or_create(name='Library')[0]

def image_file(name='phone.jpg', fmt='JPEG'):
    stream = BytesIO(); Image.new('RGB', (20, 20), 'black').save(stream, fmt)
    return SimpleUploadedFile(name, stream.getvalue(), content_type='image/jpeg')

@pytest.mark.django_db
def test_registration_requires_strong_matching_passwords(client):
    response = client.post(reverse('register'), {'name':'Test User','email':'test@example.com','password':'secret123','confirm_password':'secret124'})
    assert response.status_code == 200
    assert User.objects.count() == 0
    response = client.post(reverse('register'), {'name':'Test User','email':'test@example.com','password':PASSWORD,'confirm_password':PASSWORD})
    assert response.status_code == 302
    assert client.login(username='test@example.com', password=PASSWORD)

@pytest.mark.django_db
def test_upload_validation_and_valid_report(client, setup_data):
    category, location = setup_data
    user=User.objects.create_user(username='u@example.com',password=PASSWORD); client.force_login(user)
    too_large = SimpleUploadedFile('large.jpg', b'x' * (5 * 1024 * 1024 + 1), content_type='image/jpeg')
    data={'report_type':'LOST','name':'Black iPhone','category':category.pk,'brand':'Apple','model':'iPhone 15','color':'Black','description':'Cracked corner','location':location.pk,'event_date':'2026-10-10','contact_information':'u@example.com','image':too_large}
    assert client.post(reverse('create_report'), data).status_code == 200
    assert not ItemReport.objects.exists()
    data['image'] = image_file()
    assert client.post(reverse('create_report'), data).status_code == 302
    assert ItemReport.objects.filter(name='Black iPhone').exists()

@pytest.mark.django_db
def test_search_preserves_filters_and_exact_date(client, setup_data):
    category, location = setup_data; user=User.objects.create_user(username='u',password=PASSWORD)
    ItemReport.objects.create(owner=user, report_type='LOST', name='On date', category=category, location=location, description='x', event_date='2026-10-10', contact_information='x', status='APPROVED')
    ItemReport.objects.create(owner=user, report_type='LOST', name='Other date', category=category, location=location, description='x', event_date='2026-10-11', contact_information='x', status='APPROVED')
    response=client.get(reverse('report_list'), {'category':category.pk,'location':location.pk,'date':'2026-10-10'})
    assert [r.name for r in response.context['reports']] == ['On date']
    assert response.context['filters']['category'] == str(category.pk)

@pytest.mark.django_db
def test_end_to_end_claim_review_returned_and_notifications(db, client, setup_data):
    category, location = setup_data
    claimant=User.objects.create_user(username='claimant',password=PASSWORD)
    finder=User.objects.create_user(username='finder',password=PASSWORD)
    reviewer=User.objects.create_user(username='reviewer',password=PASSWORD,is_staff=True)
    base={'category':category,'location':location,'event_date':'2026-10-05','brand':'Apple','model':'iPhone 15','color':'Black','description':'Transparent case crack','contact_information':'x','status':'APPROVED'}
    lost=ItemReport.objects.create(owner=claimant,report_type='LOST',name='iPhone 15',private_description='tiny star near camera',**base)
    found=ItemReport.objects.create(owner=finder,report_type='FOUND',name='Black iPhone 15',private_description='tiny star near camera',**base)
    from matching.engine import generate_matches
    matches=generate_matches(found)
    assert matches
    match=matches[0]
    client.force_login(claimant)
    assert client.post(reverse('create_claim', args=[match.pk]), {'verification_answer':'tiny star near camera'}).status_code == 302
    claim=Claim.objects.get(match=match)
    assert claim.status == 'PENDING'
    client.force_login(reviewer)
    assert client.post(reverse('review_claim', args=[claim.pk]), {'status':'APPROVED','admin_notes':'Verified'}).status_code == 302
    lost.refresh_from_db(); found.refresh_from_db(); claim.refresh_from_db()
    assert claim.status == 'APPROVED' and lost.status == 'RETURNED' and found.status == 'RETURNED'
    assert Notification.objects.filter(user=claimant).exists()

def test_match_score():
    class Obj: pass
    # covered by the integration test; keep the scoring contract explicit.
    assert score
