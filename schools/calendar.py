from datetime import timedelta
from django.core.exceptions import ValidationError
from .models import Holiday, WorkingDay


def calendar_summary(year, start, end):
    if not year.start_date <= start <= end <= year.end_date:
        raise ValidationError("শিক্ষাবর্ষের বাইরে তারিখ নির্বাচন করা হয়েছে।")
    days = dict(WorkingDay.objects.filter(school_id=year.school_id, academic_year=year)
                .values_list("weekday", "is_working"))
    if len(days) != 7 or not any(days.values()):
        return None
    holidays = Holiday.objects.filter(school_id=year.school_id, academic_year=year,
        start_date__lte=end, end_date__gte=start, status="active").order_by("start_date").values_list("start_date", "end_date")

    def count(a, b):
        weeks, extra = divmod((b-a).days + 1, 7)
        return weeks * sum(days.values()) + sum(days[(a.weekday()+i) % 7] for i in range(extra))

    closures, cursor = 0, start
    for first, last in holidays:
        a, b = max(first, cursor), min(end, last)
        if b >= a:
            closures += count(a, b)
            if b == end:
                break
            cursor = b + timedelta(days=1)
    return {"working": count(start, end) - closures, "lost": closures, "total": (end-start).days + 1}
