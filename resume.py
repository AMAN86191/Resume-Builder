# Create updated resume PDF using reportlab - Professional Format

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

doc = SimpleDocTemplate("d:\\resume\\code\\Updated_Aman_Resume.pdf", pagesize=A4, leftMargin=50, rightMargin=50, topMargin=40, bottomMargin=40)
styles = getSampleStyleSheet()

content = []

# Custom styles
header_style = ParagraphStyle(
    'CustomHeader',
    parent=styles['Normal'],
    fontSize=18,
    alignment=TA_CENTER,
    spaceAfter=5
)

title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Normal'],
    fontSize=12,
    alignment=TA_CENTER,
    spaceAfter=5
)

contact_style = ParagraphStyle(
    'ContactStyle',
    parent=styles['Normal'],
    fontSize=10,
    alignment=TA_CENTER,
    spaceAfter=3
)

section_style = ParagraphStyle(
    'SectionStyle',
    parent=styles['Normal'],
    fontSize=12,
    textColor=Color(0, 0.2, 0.6),
    spaceBefore=12,
    spaceAfter=6
)

normal_style = ParagraphStyle(
    'NormalCustom',
    parent=styles['Normal'],
    fontSize=10,
    spaceAfter=4
)

bullet_style = ParagraphStyle(
    'BulletStyle',
    parent=styles['Normal'],
    fontSize=10,
    leftIndent=15,
    spaceAfter=2
)

def add_header(text):
    content.append(Paragraph(text, header_style))

def add_title(text):
    content.append(Paragraph(text, title_style))

def add_contact(text):
    content.append(Paragraph(text, contact_style))

def add_section(text):
    content.append(Paragraph(text, section_style))

def add(text):
    content.append(Paragraph(text, normal_style))

def add_bullet(text):
    content.append(Paragraph(text, bullet_style))

def add_spacer():
    content.append(Spacer(1, 5))

# Header
add_header("<b>Aman Biban</b>")
add_title("React Native Developer")
add_contact("■ <a href='mailto:amanbiban025@gmail.com'>amanbiban025@gmail.com</a> | ■ +91-8619115648")
add_contact("■ LinkedIn: <a href='https://linkedin.com/in/aman-biban-951b61342'>linkedin.com/in/aman-biban-951b61342</a> | ■ GitHub: <a href='https://github.com/AMAN86191'>github.com/AMAN86191</a>")
add_spacer()

# Profile
add_section("Profile")
add("React Native Developer with 2 years of experience in designing and developing cross-platform mobile applications. Skilled in React Native, JavaScript (ES6+), TypeScript, Redux Toolkit, Zustand, and RESTful API integration. Experienced in building responsive UI, implementing reusable components, and optimizing app performance. Strong knowledge of mobile app architecture, state management, and version control (Git). Focused on writing clean, maintainable code and delivering scalable, secure, and user-friendly applications.")
add_spacer()

# Skills
add_section("Skills")
add("React Native, Redux Toolkit, Zustand, JavaScript (ES6+), TypeScript, RESTful APIs, MySQL, Firebase, Razorpay, Cashfree, Google Sign-In, Git, HTML5, CSS3, Bootstrap, Tailwind CSS, VS Code, Android Studio, Xcode, Antigravity")
add_spacer()

# Experience
add_section("Experience")
add("<b>CoregenX | IT Solutions And Business Consultancy</b> (Dec 2025 – Present)")
add("<i>Senior React Native Developer</i>")
add_bullet("• Leading development of scalable mobile applications with production-grade architecture")
add_bullet("• Implementing advanced state management using Redux Toolkit and Zustand")
add_bullet("• Integrating payment gateways (Razorpay, Cashfree), Firebase services, and secure authentication")
add_bullet("• Optimizing performance, implementing smooth animations, and ensuring production stability")
add_bullet("• Building B2B and B2C solutions with real-time tracking and subscription management")
add_spacer()

add("<b>Tech Cartel</b> (Apr 2024 – Nov 2025)")
add("<i>Web Developer Trainee → React Native Developer</i>")
add_bullet("• Employed as a Web Developer Trainee from April 1, 2024, to November 30, 2025")
add_bullet("• During initial tenure, focused on website design and development, specifically working with UI design, admin panels, and backend development using the Laravel framework")
add_bullet("• Due to performance and technical skills, was promoted to the Mobile Application Development Team, where he utilized React Native for mobile app UI design and API integration")
add_bullet("• Work history characterized by adaptability and a commitment to technical growth")
add_spacer()

# Projects
add_section("Projects")
add("<b>Vinwash App – Smart Laundry Service Platform</b>")
add("<i>Cross-platform, Android & iOS</i>")
add_bullet("• Developed a premium mobile application for digital laundry and dry-cleaning services")
add_bullet("• Implemented flexible subscription plans (Basic, Premium, Gold) with monthly billing & management")
add_bullet("• Built smart order placement system with seamless checkout flow")
add_bullet("• Integrated live pickup & delivery location tracking")
add_bullet("• Secured payments powered by Razorpay with built-in wallet system for easy transactions")
add_bullet("• Automated GST PDF invoice generation and monthly billing system")
add_bullet("• Clean and intuitive UI with smooth Lottie animations")
add_bullet("• Designed with scalable B2B and B2C architecture for efficient order management")
add_bullet("• Android: <a href='https://play.google.com/store/apps/details?id=com.vinwash'>play.google.com/store/apps/details?id=com.vinwash</a>")
add_bullet("• iOS: <a href='https://apps.apple.com/in/app/vinwash/id6757329308'>apps.apple.com/in/app/vinwash/id6757329308</a>")
add_bullet("• Website: <a href='https://www.vinwash.com/'>www.vinwash.com</a>")
add_spacer()

add("<b>Revision24 – Test Series Platform</b>")
add("<i>Cross-platform + Web</i>")
add_bullet("• Implemented test series, contests, leaderboards, and advanced quiz logic")
add_bullet("• Integrated Firebase Cloud Messaging, Cashfree Payment Gateway, and secure authentication")
add_bullet("• Managed state with Redux Toolkit and ensured responsive design")
add_bullet("• Play Store: <a href='https://play.google.com/store/apps/details?id=com.edurevision24'>play.google.com/store/apps/details?id=com.edurevision24</a>")
add_spacer()

add("<b>Rozgaar App – Job Listing Platform</b>")
add("<i>Cross-platform, Android</i>")
add_bullet("• Built and deployed a mobile job listing app on the Google Play Store")
add_bullet("• Implemented authentication, job search, and user-hire workers functionality")
add_bullet("• Collaborating on cross-functional projects, ensuring clean code, performance optimization, and API integration")
add_bullet("• Developed mobile (React Native CLI) apps for exam preparation")
add_bullet("• State management with Redux")
add_bullet("• Play Store: <a href='https://play.google.com/store/apps/details?id=com.skilljobsrozgaar'>play.google.com/store/apps/details?id=com.skilljobsrozgaar</a>")
add_spacer()

add("<b>InstaPocket Services – Home Service Booking App</b>")
add("<i>Cross-platform, Android & iOS</i>")
add_bullet("• Developed a mobile application to book essential home and office services")
add_bullet("• Implemented services: AC repair, electrician, plumber, solar panel cleaning, sofa cleaning, CCTV installation & repair, laptop & computer repair, painting, carpentry, furniture repair, and shifting help")
add_bullet("• Features: quick booking, trusted professionals, real-time tracking, and service updates")
add_bullet("• Optimized for time and cost efficiency by providing a one-stop solution")
add_bullet("• Play Store: <a href='https://play.google.com/store/apps/details?id=com.instapocketapp'>play.google.com/store/apps/details?id=com.instapocketapp</a>")
add_spacer()

# Certifications
add_section("Certifications")
add("<b>Deloitte Technology Job Simulation</b> – Certificate of Completion, June 27, 2025")
add_spacer()

# Education
add_section("Education")
add("<b>Bachelor of Computer Applications (BCA)</b>")
add("MGSU Bikaner")
add_spacer()

doc.build(content)
print("Resume generated successfully!")
