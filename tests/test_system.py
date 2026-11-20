import pytest
from django.contrib.auth.models import User
from django.urls import reverse
from items.models import Category, Location, ItemReport
from matching.engine import score
@pytest.mark.django_db
def test_registration_and_login(client):
    response=client.post(reverse('register'),{'name':'Test User','email':'test@example.com','password':'secret123'})
    assert response.status_code==302
    assert client.login(username='test@example.com',password='secret123')
@pytest.mark.django_db
def test_create_report_and_search(client):
    user=User.objects.create_user(username='u@example.com',password='secret123'); client.force_login(user)
    category=Category.objects.get_or_create(name='Mobile Phones')[0]; location=Location.objects.get_or_create(name='Library')[0]
    response=client.post(reverse('create_report'),{'report_type':'LOST','name':'Black iPhone','category':category.pk,'brand':'Apple','model':'iPhone 15','color':'Black','description':'Cracked corner','location':location.pk,'event_date':'2026-10-10','contact_information':'u@example.com'})
    assert response.status_code==302
    assert ItemReport.objects.filter(name='Black iPhone').exists()
@pytest.mark.django_db
def test_match_score():
    category=Category.objects.create(name='Phones'); location=Location.objects.create(name='College')
    owner=User.objects.create_user(username='a',password='secret123'); finder=User.objects.create_user(username='b',password='secret123')
    base={'category':category,'location':location,'event_date':'2026-10-05','brand':'Apple','model':'iPhone 15','color':'Black','description':'Transparent case crack'}
    lost=ItemReport.objects.create(owner=owner,report_type='LOST',name='iPhone 15',contact_information='a',**base)
    found=ItemReport.objects.create(owner=finder,report_type='FOUND',name='Black iPhone 15',contact_information='b',**base)
    assert score(lost,found)['overall_score'] >= 85
