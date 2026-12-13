from difflib import SequenceMatcher
from datetime import date, datetime
from django.db.models import Q
from items.models import ItemReport, Match

def sim(a,b):
    a,b=(a or '').strip().lower(),(b or '').strip().lower()
    return SequenceMatcher(None,a,b).ratio() if a and b else 0.0

def date_value(value):
    if isinstance(value, date): return value
    return datetime.strptime(str(value), '%Y-%m-%d').date()

def score(lost, found):
    category=1.0 if lost.category_id==found.category_id else 0.0
    brand=sim(lost.brand,found.brand); model=sim(lost.model,found.model); color=sim(lost.color,found.color)
    location=sim(lost.location.name,found.location.name); date_score=max(0,1-abs((date_value(lost.event_date)-date_value(found.event_date)).days)/30)
    text=sim(f'{lost.name} {lost.description} {lost.unique_features}',f'{found.name} {found.description} {found.unique_features}')
    image=0.0
    overall=round((category*.20+brand*.15+model*.15+color*.10+location*.15+date_score*.10+text*.10+image*.05)*100,2)
    return {'category_score':category,'brand_score':brand,'model_score':model,'color_score':color,'location_score':location,'date_score':date_score,'text_score':text,'image_score':image,'overall_score':overall}

def generate_matches(report):
    # Generate a match regardless of whether the lost or found report was submitted first.
    if report.report_type == 'LOST':
        candidates = ItemReport.objects.filter(report_type='FOUND', status__in=['APPROVED','MATCHED','PENDING']).exclude(owner=report.owner)
        pairs = [(report, found) for found in candidates]
    else:
        candidates = ItemReport.objects.filter(report_type='LOST', status__in=['APPROVED','MATCHED','PENDING']).exclude(owner=report.owner)
        pairs = [(lost, report) for lost in candidates]
    results = []
    for lost, found in pairs:
        data = score(lost, found)
        if data['overall_score'] >= 30:
            match, _ = Match.objects.update_or_create(lost_item=lost, found_item=found, defaults={**data, 'status':'POSSIBLE'})
            results.append(match)
    return sorted(results, key=lambda x:x.overall_score, reverse=True)
