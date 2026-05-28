from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
import datetime
from django.utils import timezone


# -----------------------------
# Helper
# -----------------------------
def calculate_emissions(quantity, factor):
    return quantity * factor


# -----------------------------
# SAP Upload
# -----------------------------
@api_view(['POST'])
def upload_sap(request):
    data = request.data

    # FIX: always ensure org exists
    org, created = Organization.objects.get_or_create(name="Default Org")

    source = DataSource.objects.create(
        organization=org,
        source_type='SAP',
        ingestion_method='CSV'
    )

    RawData.objects.create(source=source, raw_payload=data)

    quantity = float(data.get('quantity', 0))
    emission_factor = 2.68
    emissions = calculate_emissions(quantity, emission_factor)

    record = NormalizedRecord.objects.create(
        organization=org,
        source=source,
        activity_type='fuel',
        scope='Scope1',
        quantity=quantity,
        unit='liters',
        normalized_unit='liters',
        emission_factor=emission_factor,
        emissions=emissions,
        date_start=datetime.date.today(),
        location=data.get('location', 'Unknown')
    )

    # ✅ Auto-flag logic
    if quantity == 0:
        status = 'FLAGGED'
        comment = 'Zero value detected'
    elif quantity > 10000:
        status = 'FLAGGED'
        comment = 'Unusually high value'
    else:
        status = 'PENDING'
        comment = ''

    ReviewState.objects.create(
        record=record,
        status=status,
        comments=comment
    )

    return Response({"message": "SAP data processed"})


# -----------------------------
# Utility Upload
# -----------------------------
@api_view(['POST'])
def upload_utility(request):
    data = request.data

    org, created = Organization.objects.get_or_create(name="Default Org")

    source = DataSource.objects.create(
        organization=org,
        source_type='UTILITY',
        ingestion_method='CSV'
    )

    RawData.objects.create(source=source, raw_payload=data)

    quantity = float(data.get('electricity_used', 0))
    emission_factor = 0.82
    emissions = calculate_emissions(quantity, emission_factor)

    record = NormalizedRecord.objects.create(
        organization=org,
        source=source,
        activity_type='electricity',
        scope='Scope2',
        quantity=quantity,
        unit='kWh',
        normalized_unit='kWh',
        emission_factor=emission_factor,
        emissions=emissions,
        date_start=datetime.date.today(),
        location=data.get('location', 'Unknown')
    )

    # ✅ Auto-flag
    if quantity == 0:
        status = 'FLAGGED'
        comment = 'Zero electricity usage'
    elif quantity > 50000:
        status = 'FLAGGED'
        comment = 'Unusually high electricity usage'
    else:
        status = 'PENDING'
        comment = ''

    ReviewState.objects.create(
        record=record,
        status=status,
        comments=comment
    )

    return Response({"message": "Utility data processed"})


# -----------------------------
# Travel Upload
# -----------------------------
@api_view(['POST'])
def upload_travel(request):
    data = request.data

    org, created = Organization.objects.get_or_create(name="Default Org")

    source = DataSource.objects.create(
        organization=org,
        source_type='TRAVEL',
        ingestion_method='JSON'
    )

    RawData.objects.create(source=source, raw_payload=data)

    quantity = float(data.get('distance', 0))
    emission_factor = 0.15
    emissions = calculate_emissions(quantity, emission_factor)

    record = NormalizedRecord.objects.create(
        organization=org,
        source=source,
        activity_type='travel',
        scope='Scope3',
        quantity=quantity,
        unit='km',
        normalized_unit='km',
        emission_factor=emission_factor,
        emissions=emissions,
        date_start=datetime.date.today(),
        location=data.get('location', 'Unknown')
    )

    # ✅ Auto-flag
    if quantity == 0:
        status = 'FLAGGED'
        comment = 'Zero travel distance'
    elif quantity > 20000:
        status = 'FLAGGED'
        comment = 'Unusually high travel distance'
    else:
        status = 'PENDING'
        comment = ''

    ReviewState.objects.create(
        record=record,
        status=status,
        comments=comment
    )

    return Response({"message": "Travel data processed"})


# -----------------------------
# Get Records
# -----------------------------
@api_view(['GET'])
def get_records(request):
    records = NormalizedRecord.objects.all()

    data = []
    for r in records:
        review = ReviewState.objects.filter(record=r).first()

        data.append({
            "id": r.id,
            "activity_type": r.activity_type,
            "quantity": r.quantity,
            "emissions": r.emissions,
            "location": r.location,
            "status": review.status if review else "UNKNOWN"
        })

    return Response(data)


# -----------------------------
# Review Update
# -----------------------------
@api_view(['PATCH'])
def update_review_status(request, record_id):
    try:
        review = ReviewState.objects.get(record_id=record_id)
    except ReviewState.DoesNotExist:
        return Response({"error": "Record not found"}, status=404)

    status = request.data.get('status')
    comment = request.data.get('comment', '')

    review.status = status
    review.comments = comment
    review.reviewed_at = timezone.now()
    review.save()

    return Response({"message": f"Record {status}"})

@api_view(['GET'])
def dashboard_summary(request):
    total_records = NormalizedRecord.objects.count()

    approved = ReviewState.objects.filter(status='APPROVED').count()
    rejected = ReviewState.objects.filter(status='REJECTED').count()
    flagged = ReviewState.objects.filter(status='FLAGGED').count()
    pending = ReviewState.objects.filter(status='PENDING').count()

    total_emissions = sum([r.emissions for r in NormalizedRecord.objects.all()])

    return Response({
        "total_records": total_records,
        "approved": approved,
        "rejected": rejected,
        "flagged": flagged,
        "pending": pending,
        "total_emissions": total_emissions
    })