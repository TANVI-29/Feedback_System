from django.shortcuts import render, redirect, get_object_or_404
from .models import  Student, Teacher, Feedback
import pandas as pd
from django.contrib.auth.hashers import check_password
from django.contrib import messages
# Create your views here.

# Fixed admin login credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "aiml@123"





def teacher_registration(request):
    if request.method == "POST":
        name = request.POST.get("name")
        subject = request.POST.get("subject")
        year = request.POST.get("year")
        division = request.POST.get("division")
        lab = True if request.POST.get("lab") == "on" else False
        lab_batch = request.POST.get("lab_batch") if lab else None
        elective = True if request.POST.get("elective") == "on" else False

        # Determine elective_choice based on year
        
        

        # Save teacher
        teacher = Teacher(
            name=name,
            subject=subject,
            year=year,
            division=division,
            lab=lab,
            lab_batch=lab_batch,
            elective=elective,
           
        )
        teacher.save()
        messages.success(request, "Teacher registered successfully!")
        return redirect("app:teacher_registration")

   

    return render(request, 'app/teacher_registration.html')



def landing_page(request):
    return render(request, 'app/landing_page.html')

def demo(request):
    s_count = Student.objects.count()
    t_count= Teacher.objects.count()
    f_count= Feedback.objects.count()
    print("🔑 Session check:", request.session.get('is_admin_logged_in'))

    if not request.session.get('is_admin_logged_in'):
        return redirect('app:faculty_login')
    
    return render(request, 'app/demo.html',{"s_count":s_count, "t_count":t_count, "f_count":f_count})

def faculty_login(request):
   # Fixed admin login credentials
   ADMIN_USERNAME = "admin"
   ADMIN_PASSWORD = "aiml@123"
   if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            # Set a session so admin stays logged in
            request.session['is_admin_logged_in'] = True
            print("✅ Session set:", request.session['is_admin_logged_in']) 
            return redirect('app:demo')   # redirect to your admin page
        else:
            return render(request, 'app/faculty_login.html', {'error': 'Invalid username or password'})

   return render(request, 'app/faculty_login.html')




from django.shortcuts import render
from django.contrib import messages
import pandas as pd
from .models import Student

# def student_registration(request):
#     if request.method == "POST":
#         if 'manual_submit' in request.POST:
#             # Handle manual form
#             gr_no = request.POST.get('gr_no')
#             name = request.POST.get('name')
#             roll_number = request.POST.get('roll_number')
#             student_class = request.POST.get('student_class')
#             division = request.POST.get('division')
#             lab_batch = request.POST.get('lab_batch')
#             elective = request.POST.get('elective')

#             Student.objects.create(
#                 gr_no=gr_no,
#                 name=name,
#                 roll_number=roll_number,
#                 student_class=student_class,
#                 division=division,
#                 lab_batch=lab_batch,
#                 elective=elective,
#             )
#             messages.success(request, "✅ Student registered manually!")

#         elif 'data_file' in request.FILES:
#             file = request.FILES['data_file']
#             try:
#                 df = pd.read_excel(file) if file.name.endswith(('xls', 'xlsx')) else pd.read_csv(file)

#                 expected_columns = {
#                     "GR Number": "gr_no",
#                     "Name": "name",
#                     "Roll Number": "roll_number",
#                     "Class": "student_class",
#                     "Division": "division",
#                     "Batch": "lab_batch",
#                     "Elective": "elective",
#                 }

#                 missing = [col for col in expected_columns.keys() if col not in df.columns]
#                 if missing:
#                     messages.error(request, f"❌ File is missing columns: {', '.join(missing)}")
#                 else:
#                     df = df.rename(columns=expected_columns)
#                     for _, row in df.iterrows():
#                         Student.objects.create(
#                             gr_no=row["gr_no"],
#                             name=row["name"],
#                             roll_number=row["roll_number"],
#                             student_class=row["student_class"],
#                             division=row["division"],
#                             lab_batch=row["lab_batch"],
#                             elective=row["elective"],
#                         )
#                     messages.success(request, "✅ Excel data uploaded successfully!")
#             except Exception as e:
#                 messages.error(request, f"⚠️ Error processing file: {e}")

#     # Always stay on the same page
#     return render(request, "app/student_registration.html")


# views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student  # import your Student model
import pandas as pd

def student_registration(request):
    if request.method == "POST":
        # ✅ Case 1: Manual Form Submission
        if "gr_no" in request.POST:  
            gr_no = request.POST.get("gr_no")
            username = request.POST.get("username")
            password = request.POST.get("password")
            roll_number = request.POST.get("rollNumber")
            student_class = request.POST.get("class")
            division = request.POST.get("division")
            lab_batch = request.POST.get("lab_batch")
            elective = request.POST.get("elective")

            # Save student
            Student.objects.create(
                gr_no=gr_no,
                username=username,
                password=password,
                roll_number=roll_number,
                student_class=student_class,
                division=division,
                lab_batch=lab_batch,
                elective=elective
            )
            messages.success(request, "Student registered successfully!")
            return redirect("app:student_registration")

        # ✅ Case 2: File Upload
        elif "data_file" in request.FILES:
            data_file = request.FILES["data_file"]

            # Check file extension
            if data_file.name.endswith(".csv"):
                df = pd.read_csv(data_file)
            else:
                df = pd.read_excel(data_file)

            # Loop through and save to DB
            for _, row in df.iterrows():
                Student.objects.create(
                    gr_no=row["gr_no"],
                    username=row["username"],
                    password=row["password"],
                    roll_number=row["roll_number"],
                    student_class=row["student_class"],
                    division=row["division"],
                    lab_batch=row["lab_batch"],
                    elective=row["elective"]
                )
            messages.success(request, "File uploaded successfully!")
            return redirect("app:student_registration")

    return render(request, "app/student_registration.html")

def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    messages.success(request, "Student deleted successfully!")
    return redirect("app:student_list")

# Edit Student
def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == "POST":
        student.username = request.POST.get("username")
        student.password = request.POST.get("password")
        student.roll_number = request.POST.get("roll_number")
        student.student_class = request.POST.get("student_class")
        student.division = request.POST.get("division")
        student.lab_batch = request.POST.get("lab_batch")
        student.elective = request.POST.get("elective")
        student.save()
        messages.success(request, "Student updated successfully!")
        return redirect("app:student_list")
    return render(request, "app/edit_student.html", {"student": student})



def delete_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)
    teacher.delete()
    messages.success(request, "Faculty deleted successfully!")
    return redirect("app:teacher_list")

# Edit Student
def edit_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)
    if request.method == "POST":
        teacher.name = request.POST.get("name")
        teacher.subject = request.POST.get("subject")
        teacher.year = request.POST.get("year")
        
        teacher.division = request.POST.get("division")
        teacher.lab = True if request.POST.get("lab") == "on" else False
        teacher.lab_batch = request.POST.get("labBatch") 
        teacher.elective = True if request.POST.get("elective") == "on" else False
        teacher.save()
        messages.success(request, "Faculty updated successfully!")
        return redirect("app:teacher_list")
    return render(request, "app/edit_teacher.html", {"teacher": teacher})









def student_list(request):
    students = Student.objects.all()
    return render(request, "app/student_list.html", {"students": students})

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, "app/teacher_list.html",{"teachers": teachers})

def feedback_list(request):
    feedback=Feedback.objects.all()
    for f in feedback:
        f.average = (f.q1 + f.q2 + f.q3 + f.q4 + f.q5) / 5
    return render(request, "app/feedback_list.html",{"feedbacks": feedback})

def student_login(request):
    error = None
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        print("👉 Username entered:", username)
        print("👉 Password entered:", password)

        try:
            student = Student.objects.get(username=username)
            print("✅ Found student:", student.username, student.password)

            if password == student.password:   # <---- plain text check
                print("🎉 Password matched")
                request.session['student_id'] = student.id
                return redirect('app:feedback_page')  # replace with your feedback page URL
            else:
                error = "Incorrect password"
                print("❌ Password did not match")
        except Student.DoesNotExist:
            error = "Student not found"
            print("❌ No student with username", username)

    return render(request, 'app/student_login.html', {'error': error})

# def student_login(request):
#     error = None
#     if request.method == "POST":
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         try:
#             student = Student.objects.get(username=username)
#             if password==student.password:  # if password stored hashed
#                 # login success
#                 request.session['student_id'] = student.id  # store in session
#                 return redirect('feedback_page')  # replace with your feedback page URL
#             else:
#                 error = "Incorrect password"
#         except Student.DoesNotExist:
#             error = "Student not found"

#     return render(request, 'app/student_login.html', {'error': error})


def feedback_page(request):
    from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student, Teacher, Feedback

# def feedback_page(request):
#     error = None
#     # 1️⃣ Check if student is logged in
#     student_id = request.session.get('student_id')
#     if not student_id:
#         messages.error(request, "Please login first.")
#         return redirect('app:student_login')

#     student = Student.objects.get(id=student_id)

#     # 2️⃣ Handle form submission
#     if request.method == "POST":
#         teacher_id = request.POST.get('teacher_id')
#         q1 = int(request.POST.get('q1'))
#         q2 = int(request.POST.get('q2'))
#         q3 = int(request.POST.get('q3'))
#         q4 = int(request.POST.get('q4'))
#         q5 = int(request.POST.get('q5'))

#         try:
#             teacher = Teacher.objects.get(id=teacher_id)
#         except Teacher.DoesNotExist:
#             messages.error(request, "Invalid teacher!")
#             return redirect('app:feedback_page')

        
#         if not all([q1, q2, q3, q4, q5]):
#             error = "Please answer all questions before submitting."
#         else:
#            Feedback.objects.create(
#             student=student,
#             teacher=teacher,
#             q1=q1,
#             q2=q2,
#             q3=q3,
#             q4=q4,
#             q5=q5
#         )

#         print(error)
#         return redirect('app:feedback_page')  # or you can redirect to next teacher page

#     # 3️⃣ GET request → render feedback page
#     teachers = Teacher.objects.all()
#     return render(request, 'app/teacher2_feedback.html', {'teachers': teachers,'error': error})




from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student, Teacher, Feedback

from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib import messages
from .models import Student, Teacher, Feedback

# def feedback_page(request):
#     # 1️⃣ Check if student is logged in
#     student_id = request.session.get('student_id')
#     if not student_id:
#         messages.error(request, "Please login first.")
#         return redirect('app:student_login')

#     student = Student.objects.get(id=student_id)

#     # 2️⃣ Handle AJAX POST for a single teacher
#     if request.method == "POST" and request.headers.get('x-requested-with') == 'XMLHttpRequest':
#         teacher_id = request.POST.get('teacher_id')
#         q1 = request.POST.get('q1')
#         q2 = request.POST.get('q2')
#         q3 = request.POST.get('q3')
#         q4 = request.POST.get('q4')
#         q5 = request.POST.get('q5')

#         if not all([teacher_id, q1, q2, q3, q4, q5]):
#             return JsonResponse({"status": "error", "message": "Please answer all questions."})

#         try:
#             teacher = Teacher.objects.get(id=teacher_id)
#         except Teacher.DoesNotExist:
#             return JsonResponse({"status": "error", "message": "Invalid teacher."})

#         # Save feedback
#         Feedback.objects.create(
#             student=student,
#             teacher=teacher,
#             q1=int(q1),
#             q2=int(q2),
#             q3=int(q3),
#             q4=int(q4),
#             q5=int(q5)
#         )

#         return JsonResponse({"status": "success", "message": "Feedback saved."})

#     # 3️⃣ GET request → render feedback page
#     teachers = Teacher.objects.all()
#     return render(request, 'app/teacher2_feedback.html', {'teachers': teachers})



# def feedback_page(request):
#     # 1️⃣ Check if student is logged in
#     student_id = request.session.get('student_id')
#     if not student_id:
#         messages.error(request, "Please login first.")
#         return redirect('app:student_login')

#     student = Student.objects.get(id=student_id)

#     # 2️⃣ Handle form submission
#     if request.method == "POST":
#         teacher_id = request.POST.get('teacher_id')
#         q1 = request.POST.get('q1')
#         q2 = request.POST.get('q2')
#         q3 = request.POST.get('q3')
#         q4 = request.POST.get('q4')
#         q5 = request.POST.get('q5')

#         # Check if all questions are answered
#         if not all([q1, q2, q3, q4, q5]):
#             messages.error(request, "Please answer all questions before submitting.")
#             return redirect('app:feedback_page')

#         try:
#             teacher = Teacher.objects.get(id=teacher_id)
#         except Teacher.DoesNotExist:
#             messages.error(request, "Invalid teacher!")
#             return redirect('app:feedback_page')

#         # Convert to int and save
#         Feedback.objects.create(
#             student=student,
#             teacher=teacher,
#             q1=int(q1),
#             q2=int(q2),
#             q3=int(q3),
#             q4=int(q4),
#             q5=int(q5)
#         )

#         messages.success(request, "Feedback submitted successfully!")
#         return redirect('app:feedback_page')  # or next teacher / thank you page

#     # 3️⃣ GET request → render feedback page
#     teachers = Teacher.objects.all()
#     return render(request, 'app/teacher2_feedback.html', {'teachers': teachers})
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student, Teacher, Feedback

# def feedback_page(request):
#     # 1️⃣ Check if student is logged in
#     student_id = request.session.get('student_id')
#     if not student_id:
#         messages.error(request, "Please login first.")
#         return redirect('app:student_login')

#     student = Student.objects.get(id=student_id)
#     teachers = Teacher.objects.all()

#     if request.method == "POST":
#         # Loop through all feedbacks sent from hidden inputs
#         for key, value in request.POST.items():
#             if key.startswith("feedback_"):  # e.g. feedback_0_teacher_id
#                 parts = key.split('_')  # ['feedback', '0', 'teacher_id']
#                 idx = parts[1]
#                 field = parts[2]

#                 # Collect feedback values per teacher
#                 # We'll store in a dict per teacher
#                 if f'teacher_{idx}' not in locals():
#                     locals()[f'teacher_{idx}'] = {}
#                 locals()[f'teacher_{idx}'][field] = value

#         # Save each teacher feedback
#         for idx in range(len(teachers)):
#             fb = locals().get(f'teacher_{idx}')
#             if not fb:
#                 continue

#             teacher_id = fb['teacher_id']
#             teacher = Teacher.objects.get(id=teacher_id)

#             # Check if feedback already exists
#             if Feedback.objects.filter(student=student, teacher=teacher).exists():
#                 continue  # skip saving again

#             Feedback.objects.create(
#                 student=student,
#                 teacher=teacher,
#                 q1=int(fb['q1']),
#                 q2=int(fb['q2']),
#                 q3=int(fb['q3']),
#                 q4=int(fb['q4']),
#                 q5=int(fb['q5'])
#             )

#         messages.success(request, "Feedback submitted successfully!")
#         return redirect('app:success')  # redirect to a thank-you page

#     # GET request → check which teachers student already gave feedback to
#     already_feedback = Feedback.objects.filter(student=student).values_list('teacher_id', flat=True)
#     return render(request, 'app/teacher2_feedback.html', {
#         'teachers': teachers,
#         'already_feedback': already_feedback
#     })

def success(request):
    return render(request, 'app/success.html')

from django.shortcuts import render, redirect
from .models import Student, Teacher, Feedback


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student, Teacher, Feedback



def feedback_page(request):
    # 🧑 Get logged-in student
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('app:student_login')
    student = Student.objects.get(id=student_id)

    # 👀 Check if already submitted
    if student.feedback_status == "Yes":
        messages.info(request, "✅ You have already submitted your feedback.")
        return redirect('app:success')

    teachers = list(Teacher.objects.all())
    total_teachers = len(teachers)
    print("👨‍🏫 Total teachers to review:", total_teachers)

    # 🧾 Check if student has already filled feedback for all teachers
    existing_feedback_count = Feedback.objects.filter(student=student).count()
    if existing_feedback_count == total_teachers and total_teachers > 0:
        student.feedback_status = "Yes"
        student.save()
        messages.info(request, "✅ You have already submitted your feedback.")
        return redirect('app:success')

    # 🔁 Get or initialize session data
    current_index = request.session.get('current_teacher_index', 0)
    feedback_data = request.session.get('feedback_data', [None] * total_teachers)

    if request.method == "POST":
        teacher = teachers[current_index]
        teacher_id = teacher.id

        # 📝 Get selected values
        q1 = request.POST.get('q1')
        q2 = request.POST.get('q2')
        q3 = request.POST.get('q3')
        q4 = request.POST.get('q4')
        q5 = request.POST.get('q5')

        # 🧠 Store temporarily
        feedback_data[current_index] = {
            'teacher_id': teacher_id,
            'q1': q1,
            'q2': q2,
            'q3': q3,
            'q4': q4,
            'q5': q5,
        }

        # ▶️ Next teacher
        if 'next' in request.POST:
            if current_index < total_teachers - 1:
                current_index += 1

        # ◀️ Previous teacher
        elif 'previous' in request.POST:
            if current_index > 0:
                current_index -= 1

        # ✅ Final Submit
        elif 'submit' in request.POST:
            for data in feedback_data:
                if not data or '' in data.values():
                    return render(request, 'app/teacher2_feedback.html', {
                        'teacher': teachers[current_index],
                        'current_index': current_index + 1,
                        'total_teachers': total_teachers,
                        'error': '⚠️ Please answer all questions for all teachers before submitting.'
                    })

            # 💾 Save all feedbacks to DB
            for data in feedback_data:
                teacher = Teacher.objects.get(id=data['teacher_id'])
                Feedback.objects.create(
                    student=student,
                    teacher=teacher,
                    q1=int(data['q1']),
                    q2=int(data['q2']),
                    q3=int(data['q3']),
                    q4=int(data['q4']),
                    q5=int(data['q5']),
                )

            # 🟢 Mark feedback status as Yes
            student.feedback_status = "Yes"
            student.save()

            # 🧹 Clear session
            request.session.pop('feedback_data', None)
            request.session.pop('current_teacher_index', None)

           
            return redirect('app:success')

        # 🔁 Update session after navigation
        request.session['feedback_data'] = feedback_data
        request.session['current_teacher_index'] = current_index

    # ✨ Load current teacher data if any
    current_feedback = feedback_data[current_index] if feedback_data[current_index] else {}

    return render(request, 'app/teacher2_feedback.html', {
        'teacher': teachers[current_index],
        'current_index': current_index + 1,
        'total_teachers': total_teachers,
        'feedback': current_feedback,
        'teachers': teachers
    })
  

#


def reset_all_feedback(request):
    students_with_feedback = Student.objects.filter(feedback_status="Yes")

    count = 0  # just to count how many got reset

    for student in students_with_feedback:
        # ❌ Delete all feedback entries for that student
        Feedback.objects.filter(student=student).delete()

        # 🔄 Reset their feedback status to "No"
        student.feedback_status = "No"
        student.save()

        count += 1

    # ✅ Show success message
 

    messages.success(request, "✅ All students feedback status has been reset.")
    return redirect('app:student_list')  # or wherever your admin page is




from django.db.models import Avg, F, ExpressionWrapper, FloatField
from django.shortcuts import render
from .models import Feedback, Teacher

def teacher_avg_report(request):
    # Calculate per-question averages for each teacher
    teacher_avg = (
        Feedback.objects
        .values('teacher__id', 'teacher__name')
        .annotate(
            avg_q1=Avg('q1'),
            avg_q2=Avg('q2'),
            avg_q3=Avg('q3'),
            avg_q4=Avg('q4'),
            avg_q5=Avg('q5'),
        )
    )

    # Calculate total average (Q1–Q5 combined)
    for t in teacher_avg:
        total = (t['avg_q1'] + t['avg_q2'] + t['avg_q3'] + t['avg_q4'] + t['avg_q5']) / 5
        t['total_avg'] = round(total, 2)

    return render(request, 'app/teacher_avg_report.html', {'teacher_avg': teacher_avg})
