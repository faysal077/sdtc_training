from django import forms
from .models import Course

class CourseForm(forms.ModelForm):
    COURSE_CHOICES = [
        ('------------', '------------'),
        ('রিপেয়ারিং ইলেক্ট্রনিক্স গুডস', 'রিপেয়ারিং ইলেক্ট্রনিক্স গুডস'),
        ('রেফ্রিজারেশন অ্যান্ড এয়‍্যারকন্ডিশনার রিপেয়ারিং', 'রেফ্রিজারেশন অ্যান্ড এয়‍্যারকন্ডিশনার রিপেয়ারিং'),
        ('ইলেক্ট্রিক্যাল হাউজ ওয়্যারিং এন্ড মটর উইন্ডিং', 'ইলেক্ট্রিক্যাল হাউজ ওয়্যারিং এন্ড মটর উইন্ডিং'),
        ('ফিটিং কাম মেশিন শপ প্র্যাক্টিসেস এন্ড ওয়েল্ডিং', 'ফিটিং কাম মেশিন শপ প্র্যাক্টিসেস এন্ড ওয়েল্ডিং'),
        ('কম্পিউটার অফিস এপ্লিকেশন এন্ড হার্ডওয়্যার মেইন্টিন্যন্স', 'কম্পিউটার অফিস এপ্লিকেশন এন্ড হার্ডওয়্যার মেইন্টিন্যন্স'),
        ('মোবাইল ফোন রিপেয়ারিং', 'মোবাইল ফোন রিপেয়ারিং'),
        ('কাটিং ও সেলাই প্রশিক্ষণ', 'কাটিং ও সেলাই প্রশিক্ষণ'),
        ('ফুড প্রসেসিং', 'ফুড প্রসেসিং'),
        ('বিউটিফিকেশন প্রশিক্ষণ কোর্স', 'বিউটিফিকেশন প্রশিক্ষণ কোর্স'),
        ('ব্লক ও বাটিক প্রিন্টিং', 'ব্লক ও বাটিক প্রিন্টিং'),
        ('হস্তশিল্প পণ্য তৈরি প্রশিক্ষণ', 'হস্তশিল্প পণ্য তৈরি প্রশিক্ষণ'),
        ('কম্পিউটার গ্রাফিক্স ডিজাইন এন্ড ভিডিও এডিটিং', 'কম্পিউটার গ্রাফিক্স ডিজাইন এন্ড ভিডিও এডিটিং'),
        ('অটোমোবাইল রিপেয়ারিং', 'অটোমোবাইল রিপেয়ারিং'),
        ('ওয়েব ডিজাইন এন্ড ডেভেলপমেন্ট', 'ওয়েব ডিজাইন এন্ড ডেভেলপমেন্ট'),
        ('বেসিক ভিডিও এডিটিং', 'বেসিক ভিডিও এডিটিং'),
        ('গার্মেন্টস এক্সেসরিজ রিপেয়ারিং', 'গার্মেন্টস এক্সেসরিজ রিপেয়ারিং'),
        ('কম্পিউটার অফিস প্যাকেজ এন্ড ইন্টারনেট ব্রাউজিং', 'কম্পিউটার অফিস প্যাকেজ এন্ড ইন্টারনেট ব্রাউজিং'),
    ]
    DURATION_CHOICES = [
        ('3', '3'),
        ('6', '6'),
    ]
    Course_name = forms.ChoiceField(choices=COURSE_CHOICES, label="Course Name")
    Course_duration = forms.ChoiceField(choices=DURATION_CHOICES, label="Course Duration")
    class Meta:
        model = Course
        #fields = ["Center_id", "Course_name", "Course_duration", "Batch_number"]
        fields = ["Center_id", "Course_name", "Course_duration"]
        widgets = {
            "Course_name": forms.TextInput(attrs={"class": "form-control"}),
            "Course_duration": forms.TextInput(attrs={"class": "form-control"}),
            #"Batch_number": forms.NumberInput(attrs={"class": "form-control"}),
            # Center_id is readonly because it will be auto-filled
            "Center_id": forms.NumberInput(attrs={"class": "form-control", "readonly": "readonly"}),
        }
