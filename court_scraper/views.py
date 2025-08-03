from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import CourtCase,ScrapLog 
from datetime import datetime
from django.contrib import messages
from django.core.paginator import Paginator



# 🔹 View to simulate scraping and insert multiple fake cases
def scrape_court_data(request):
    sample_cases = [
        {
            "case_number": "ABC123/2024",
            "case_type": "Civil",
            "case_year": 2024,
            "petitioner": "John Doe",
            "respondent": "Jane Smith",
            "court_name": "Kerala High Court",
            "filing_date": datetime.strptime("2024-08-01", "%Y-%m-%d").date(),
            "status": "Pending",
            "next_hearing_date": datetime.strptime("2024-08-20", "%Y-%m-%d").date(),
            "pdf_link": "https://example.com/abc123.pdf"
        },
        {
            "case_number": "XYZ456/2024",
            "case_type": "Criminal",
            "case_year": 2024,
            "petitioner": "Ram Kumar",
            "respondent": "State Govt",
            "court_name": "Delhi High Court",
            "filing_date": datetime.strptime("2024-07-27", "%Y-%m-%d").date(),
            "status": "Closed",
            "next_hearing_date": None,
            "pdf_link": "https://example.com/xyz456.pdf"
        },
        {
            "case_number": "MNO789/2024",
            "case_type": "Writ",
            "case_year": 2024,
            "petitioner": "Ayesha Khan",
            "respondent": "Union Bank",
            "court_name": "Bombay High Court",
            "filing_date": datetime.strptime("2024-07-15", "%Y-%m-%d").date(),
            "status": "Pending",
            "next_hearing_date": datetime.strptime("2024-08-25", "%Y-%m-%d").date(),
            "pdf_link": ""
        },
    ]

    added = 0
    skipped = 0

    for data in sample_cases:
        if not CourtCase.objects.filter(case_number=data["case_number"]).exists():
            try:
                CourtCase.objects.create(**data)
                added += 1
            except Exception as e:
                messages.error(request, f"❌ Failed to add case {data['case_number']}: {e}")
        else:
            skipped += 1

    if added > 0:
        messages.success(request, f"✅ {added} new case(s) added.")
    if skipped > 0:
        messages.info(request, f"ℹ️ {skipped} case(s) already existed.")

    ScrapLog.objects.create(
        added_count=added,
        skipped_count=skipped,
        notes="Dummy scrape from button"
    )

    return redirect('dashboard')


# 🔹 Dashboard with Search + Pagination
def dashboard(request):
    query = request.GET.get('q', '')
    if query:
        case_list = CourtCase.objects.filter(case_number__icontains=query).order_by('-filing_date')
    else:
        case_list = CourtCase.objects.all().order_by('-filing_date')

    paginator = Paginator(case_list, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'court_scraper/dashboard.html', {
        'cases': page_obj,
        'query': query,
        'page_obj': page_obj
    })


# 🔹 Add Case View
def add_case(request):
    if request.method == 'POST':
        case_number = request.POST.get('case_number')
        case_type = request.POST.get('case_type')
        case_year = request.POST.get('case_year')
        petitioner = request.POST.get('petitioner')
        respondent = request.POST.get('respondent')
        court_name = request.POST.get('court_name')
        filing_date = request.POST.get('filing_date')
        status = request.POST.get('status')
        next_hearing_date = request.POST.get('next_hearing_date') or None
        pdf_link = request.POST.get('pdf_link') or None

        if not CourtCase.objects.filter(case_number=case_number).exists():
            CourtCase.objects.create(
                case_number=case_number,
                case_type=case_type,
                case_year=case_year,
                petitioner=petitioner,
                respondent=respondent,
                court_name=court_name,
                filing_date=filing_date,
                status=status,
                next_hearing_date=next_hearing_date,
                pdf_link=pdf_link
            )
            messages.success(request, "✅ New case added successfully.")
            return redirect('dashboard')
        else:
            messages.warning(request, "⚠️ Case already exists.")

    return render(request, 'court_scraper/add_case.html')


# 🔹 Edit Case View
def edit_case(request, case_id):
    case = get_object_or_404(CourtCase, id=case_id)

    if request.method == 'POST':
        case.case_number = request.POST.get('case_number')
        case.case_type = request.POST.get('case_type')
        case.case_year = request.POST.get('case_year')
        case.petitioner = request.POST.get('petitioner')
        case.respondent = request.POST.get('respondent')
        case.court_name = request.POST.get('court_name')
        case.filing_date = request.POST.get('filing_date')
        case.status = request.POST.get('status')
        case.next_hearing_date = request.POST.get('next_hearing_date') or None
        case.pdf_link = request.POST.get('pdf_link') or None
        case.save()
        messages.success(request, "✅ Case updated successfully.")
        return redirect('dashboard')

    return render(request, 'court_scraper/edit_case.html', {'case': case})


# 🔹 Delete Case View
def delete_case(request, case_id):
    case = get_object_or_404(CourtCase, id=case_id)
    case.delete()
    messages.success(request, "🗑️ Case deleted successfully.")
    return redirect('dashboard')
