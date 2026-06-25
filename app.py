import streamlit as st

st.set_page_config(
    page_title="Career Compass AI",
    layout="wide"
)

# ================= HOME DESIGN =================
if "page" not in st.session_state:
    st.session_state.page = "Home"

st.sidebar.title("Career Compass AI")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "After 12th Guidance", "College Guidance", "About"]
)

#================ EXPANDED DATABASE (15+ CAREERS) =================

GROUP_INTERESTS = {
"Biology": ["Medicine", "Research", "Biotechnology", "Allied Health", "Agriculture"],
"Computer Science": ["AI / Tech", "Cyber Security", "Data Science", "Robotics", "Game Dev"],
"Commerce": ["Business", "Finance", "Marketing", "Accounting", "Banking"],
"Arts": ["Design", "Government", "Media", "Law", "Journalism"]
}

DATA = {

"Medicine": {
    "courses": ["MBBS", "BDS", "BAMS", "BHMS", "BPT", "BPharm", "Nursing", "Radiology"],
    "careers": ["Doctor", "Dentist", "Nurse", "Pharmacist", "Physiotherapist"],
    "skills": ["Biology", "Chemistry", "Patient Care"]
},

"Research": {
    "courses": ["BSc Biotechnology", "Microbiology", "Genetics", "Biochemistry"],
    "careers": ["Scientist", "Researcher", "Lab Technician"],
    "skills": ["Analysis", "Research", "Observation"]
},

"Biotechnology": {
    "courses": ["BSc Biotech", "MSc Biotech", "Genetic Engineering"],
    "careers": ["Biotech Engineer", "Lab Scientist"],
    "skills": ["Biology", "Lab Skills"]
},

"Agriculture": {
    "courses": ["BSc Agriculture", "BSc Horticulture", "BSc Forestry", "BTech Agricultural Engineering"],
    "careers": ["Agricultural Officer", "Farm Manager", "Soil Scientist", "Agribusiness Manager"],
    "skills": ["Soil Knowledge", "Field Work", "Observation", "Problem Solving"]
},

"Allied Health": {
    "courses": ["BPT", "Radiology", "Lab Technology", "Optometry"],
    "careers": ["Physiotherapist", "Radiologist", "Technician"],
    "skills": ["Patient Care", "Medical Knowledge"]
},

"AI / Tech": {
    "courses": ["BTech CSE", "BCA", "AI Engineering", "Data Science", "Machine Learning"],
    "careers": ["Software Engineer", "AI Engineer", "Data Scientist", "ML Engineer"],
    "skills": ["Python", "Coding", "Problem Solving"]
},

"Cyber Security": {
    "courses": ["Cyber Security", "BTech IT", "Ethical Hacking"],
    "careers": ["Security Analyst", "Ethical Hacker"],
    "skills": ["Networking", "Linux", "Security"]
},

"Data Science": {
    "courses": ["BSc Data Science", "MSc Data Science", "Machine Learning", "Big Data Analytics"],
    "careers": ["Data Scientist", "Data Analyst", "Business Analyst", "AI Researcher"],
    "skills": ["Python", "Statistics", "Excel", "Problem Solving"]
},

"Robotics": {
    "courses": ["BTech Robotics Engineering", "Mechatronics", "AI & Robotics"],
    "careers": ["Robotics Engineer", "Automation Engineer", "Embedded Engineer"],
    "skills": ["Python", "Electronics", "Physics", "Problem Solving"]
},

"Game Dev": {
    "courses": ["BSc Game Design", "Unity Course", "Unreal Engine Course", "Animation"],
    "careers": ["Game Developer", "Game Designer", "3D Animator"],
    "skills": ["C++ / C#", "Unity", "Creativity", "Design Thinking"]
},

"Business": {
    "courses": ["BBA", "BCom", "MBA", "Business Analytics"],
    "careers": ["Manager", "Analyst", "Entrepreneur"],
    "skills": ["Communication", "Leadership"]
},

"Finance": {
    "courses": ["BCom Finance", "CA", "CMA", "MBA Finance"],
    "careers": ["Accountant", "Financial Analyst", "Auditor"],
    "skills": ["Excel", "Accounting", "Math"]
},

"Marketing": {
    "courses": ["BBA Marketing", "MBA Marketing", "Digital Marketing"],
    "careers": ["Marketing Manager", "SEO Specialist", "Brand Manager"],
    "skills": ["Communication", "Creativity", "Social Media", "Analytics"]
},

"Accounting": {
    "courses": ["BCom Accounting", "CA", "CMA", "MBA Finance"],
    "careers": ["Accountant", "Auditor", "Tax Consultant"],
    "skills": ["Maths", "Excel", "Accounting", "Accuracy"]
},

"Banking": {
    "courses": ["BCom Banking", "MBA Finance", "Banking Diploma"],
    "careers": ["Bank Manager", "PO", "Clerk", "Loan Officer"],
    "skills": ["Communication", "Reasoning", "Math", "Discipline"]
},

"Design": {
    "courses": ["BDes", "UI/UX", "Graphic Design", "Animation"],
    "careers": ["Designer", "UI Designer", "Animator"],
    "skills": ["Creativity", "Design Thinking"]
},

"Government": {
    "courses": ["BA Public Admin", "Political Science", "Criminology"],
    "careers": ["IAS Officer", "IPS Officer", "SSC Officer"],
    "skills": ["GK", "Reasoning", "Discipline", "Current Affairs"]
},

"Media": {
    "courses": ["Journalism", "Mass Communication", "Media Studies"],
    "careers": ["Reporter", "Editor", "Content Creator"],
    "skills": ["Writing", "Communication"]
},

"Law": {
    "courses": ["BA LLB", "BBA LLB", "LLB"],
    "careers": ["Lawyer", "Judge", "Legal Advisor"],
    "skills": ["Communication", "Logical Thinking", "Reading"]
},

"Journalism": {
    "courses": ["BA Journalism", "Mass Communication", "Digital Media"],
    "careers": ["Journalist", "News Reporter", "Editor"],
    "skills": ["Writing", "Communication", "Research"]
}

}

# ================= HOME PAGE =================

if page == "Home":

    st.title(" Career Compass AI")
    st.subheader("AI Powered Career Guidance Platform")

    st.markdown("""
    ### Welcome!

    This app helps students choose:

    - Right Course  
    - Right Career  
    - Right Skills  
    - Learning Path  
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Courses", "1000+")

    with col2:
        st.metric("Careers", "500+")

    with col3:
        st.metric("Skills", "5000+")

    st.success("SDG 4 - Quality Education")
    st.success("SDG 8 - Decent Work & Growth")

elif page == "After 12th Guidance":

    st.title("After 12th Career Guidance")

    name = st.text_input("Enter Your Name")

    group = st.selectbox(
        "Select 12th Group",
        list(GROUP_INTERESTS.keys())
    )

    interest = st.selectbox(
        "Select Your Interest",
        GROUP_INTERESTS[group]
    )

    if st.button("Get Recommendation"):

        if name.strip() == "":
            st.error("Please enter your name")
            st.stop()

        st.success(f"Hello {name}")

        # ================= COURSES =================
        st.subheader(" Courses")

        if interest in DATA:
            for c in DATA[interest]["courses"]:
                st.write("✔", c)
        else:
            st.warning(" No course mapping found for this interest")

        # ================= CAREERS =================
        st.subheader(" Careers")

        if interest in DATA:
            for c in DATA[interest]["careers"]:
                st.write("⭐", c)
        else:
            st.warning(" No career mapping found for this interest")

        # ================= SKILLS =================
        st.subheader(" Skills Required")

        if interest in DATA:
            for s in DATA[interest]["skills"]:
                st.write("✔", s)
        else:
            st.warning(" No skills mapping found for this interest")

# ================= COLLEGE GUIDANCE =================
elif page == "College Guidance":

    st.title(" College Career Intelligence System")

    course = st.text_input("Enter Your Course (BCA, B.Tech, B.Com, BSc, etc)")

    interest = st.selectbox(
        "Select Your Career Interest",
        [
            "AI / Tech",
            "Cyber Security",
            "Data Science",
            "Business",
            "Finance",
            "Design",
            "Media",
            "Government",
            "Research",
            "Healthcare"
        ]
    )

    level = st.selectbox(
        "Skill Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    skills = st.multiselect(
        "Select Your Skills",
        ["Python", "Coding", "Biology", "Communication",
         "Leadership", "Design Thinking", "Problem Solving",
         "Finance", "Writing", "Analysis", "Creativity"]
    )

    # ================= 15+ CAREER DATABASE =================

    COLLEGE_DATA = {
        "AI / Tech": {
            "courses": [
                "BTech CSE", "BCA", "AI Engineering", "Data Science",
                "Machine Learning", "Cloud Computing", "Robotics",
                "Software Engineering", "IT Engineering"
            ],
            "careers": [
                "Software Engineer", "AI Engineer", "Data Scientist",
                "ML Engineer", "Full Stack Developer", "DevOps Engineer"
            ],
            "skills": ["Python", "Coding", "Problem Solving"]
        },

        "Cyber Security": {
            "courses": [
                "Cyber Security", "Ethical Hacking", "BTech IT",
                "Network Security", "Digital Forensics"
            ],
            "careers": [
                "Security Analyst", "Ethical Hacker",
                "Security Engineer", "Penetration Tester"
            ],
            "skills": ["Networking", "Linux", "Security"]
        },

        "Data Science": {
            "courses": [
                "BSc Data Science", "MSc Data Science",
                "Machine Learning", "Big Data Analytics"
            ],
            "careers": [
                "Data Scientist", "Data Analyst",
                "Business Analyst", "AI Researcher"
            ],
            "skills": ["Python", "Statistics", "Analysis"]
        },

        "Business": {
            "courses": [
                "BBA", "BCom", "MBA", "Business Analytics",
                "International Business", "E-Commerce"
            ],
            "careers": [
                "Manager", "Business Analyst", "Entrepreneur",
                "Marketing Manager", "HR Manager"
            ],
            "skills": ["Communication", "Leadership"]
        },

        "Finance": {
            "courses": [
                "BCom Finance", "CA", "CMA", "MBA Finance",
                "Banking", "Investment Banking"
            ],
            "careers": [
                "Accountant", "Financial Analyst",
                "Investment Banker", "Auditor"
            ],
            "skills": ["Excel", "Accounting", "Math"]
        },

        "Design": {
            "courses": [
                "BDes", "UI/UX Design", "Graphic Design",
                "Animation", "Fashion Design", "Interior Design"
            ],
            "careers": [
                "UI Designer", "UX Designer", "Graphic Designer",
                "Animator", "Fashion Designer"
            ],
            "skills": ["Creativity", "Design Thinking"]
        },

        "Media": {
            "courses": [
                "Journalism", "Mass Communication",
                "Media Studies", "Digital Media"
            ],
            "careers": [
                "Reporter", "Editor", "Content Creator",
                "Social Media Manager"
            ],
            "skills": ["Writing", "Communication"]
        },

        "Government": {
            "courses": [
                "BA Public Admin", "Political Science",
                "Criminology", "Law"
            ],
            "careers": [
                "IAS Officer", "IPS Officer",
                "SSC Jobs", "Bank Jobs"
            ],
            "skills": ["GK", "Reasoning", "Discipline"]
        },

        "Research": {
            "courses": [
                "BSc Science", "MSc", "PhD Path",
                "Biotech Research", "Physics Research"
            ],
            "careers": [
                "Scientist", "Research Analyst",
                "Lecturer", "Lab Scientist"
            ],
            "skills": ["Research", "Analysis"]
        },

        "Healthcare": {
            "courses": [
                "MBBS", "BDS", "BAMS", "BHMS",
                "Nursing", "Pharmacy", "Physiotherapy"
            ],
            "careers": [
                "Doctor", "Dentist", "Nurse",
                "Pharmacist", "Physiotherapist"
            ],
            "skills": ["Biology", "Chemistry", "Patient Care"]
        }
    }

    # ================= OUTPUT =================

    if st.button("Generate Career Report"):

        if course.strip() == "":
            st.error("Please enter your course")
            st.stop()

        st.success(" Smart Career Report Generated")

        data = COLLEGE_DATA[interest]

        st.subheader(" Recommended Courses")
        for c in data["courses"]:
            st.write("✔", c)

        st.subheader(" Career Options")
        for c in data["careers"]:
            st.write("➡", c)

        st.subheader(" Skill Gap Analysis")

        missing = [s for s in data["skills"] if s not in skills]

        if missing:
            for m in missing:
                st.write("❌ Missing:", m)
        else:
            st.success(" All Skills Matched!")

        score = max(0, 100 - len(missing) * 12)
        st.metric("Career Fit Score", f"{score}%")

        # ================= ROADMAP =================

        st.subheader(" Learning Roadmap")

        if level == "Beginner":
            roadmap = ["Basics", "Practice", "Mini Projects", "Internship"]
        elif level == "Intermediate":
            roadmap = ["Advanced Learning", "Projects", "Portfolio", "Internship"]
        else:
            roadmap = ["Industry Projects", "Certifications", "Job Apply"]

        for r in roadmap:
            st.write("➡", r)

        # ================= FINAL STATUS =================

        if score >= 85:
            st.success(" Excellent - Job Ready")
        elif score >= 60:
            st.warning(" Good - Improve Skills")
        else:
            st.error(" Needs Strong Improvement")

# ================= ABOUT PAGE =================
else:

    st.title(" About Career Compass AI")

    st.markdown("""
---

##  What is Career Compass AI?

Career Compass AI is a smart career guidance system that helps students choose the right career path after school and college.

It considers:

-  Academic background  
-  Interests  
-  Skills  
-  Career demand  

---

##  Key Features

✔ After 12th Career Guidance  
✔ College Career Intelligence System  
✔ Skill Gap Analysis  
✔ Career Fit Score Calculation  
✔ Personalized Learning Roadmap  
✔ 15+ Career Fields Coverage  

---

##  How It Works

1. Select your group or interest  
2. Enter your skills  
3. System analyzes matching careers  
4. Shows missing skills  
5. Gives improvement roadmap  

---

##  Career Domains Covered

- AI / Tech   
- Cyber Security   
- Data Science   
- Business & Finance   
- Design & Media  
- Healthcare 
- Research   
- Government Jobs   

---

##  Goal

👉 Help students make **clear career decisions**  
👉 Reduce confusion after 12th / college  
👉 Build skill-based career awareness  

---

## 🧠 Tech Stack

- Python   
- Streamlit  
- Rule-based Recommendation System  

---

## 💡 Future Improvements

- AI Career Chatbot   
- Real-time Job Market Data   
- College Ranking System   
- Resume Builder Integration  

---
""")

    st.success(" Built for Smart Career Planning")
    st.info("Version 1.0 - Career Compass AI")