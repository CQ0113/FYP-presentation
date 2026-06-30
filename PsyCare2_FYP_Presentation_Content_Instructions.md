# PsyCare 2.0 FYP Presentation — Content Generation Instructions

## 1. Main Purpose

Generate a clear FYP presentation for **PsyCare 2.0: Enhancing UTM Mental Health Services Through AI-Assisted Triage, Moderated Peer Support, and Data-Driven Monitoring**.

The presentation should convince the evaluator that the project is solving a real mental health service problem, not just adding random features. The content should focus strongly on:

1. The real mental health support gap.
2. The limitations of the existing PsyCare system.
3. How PsyCare 2.0 solves those limitations.
4. Evidence that the project has proper software engineering work: requirements, diagrams, architecture, database design, UI, and implementation plan.

Do **not** focus on visual style, theme, animation, or template. This instruction is only for **content generation**.

---

## 2. Core Storyline

Use this storyline throughout the presentation:

> Mental health issues among Malaysian youth are rising, but the existing PsyCare system is still mainly administrative. It supports booking, scheduling, declaration, and self-assessment, but it does not provide proactive monitoring, automated risk identification, integrated online counselling, or support while clients wait for counselling sessions. PsyCare 2.0 enhances the system into a proactive web-based mental health support platform that helps counsellors identify high-risk clients earlier, reduces manual workload, and gives clients more continuous support before, during, and after counselling sessions.

The tone should be confident, academic, and evaluator-friendly.

---

## 3. Recommended Slide Flow

The presentation should use around **16–18 content slides**. Keep the text short on each slide and use visuals where possible.

---

# Slide-by-Slide Content Instruction

## Slide 1 — Title

**Title:**
PsyCare 2.0: Enhancing UTM Mental Health Services Through AI-Assisted Triage, Moderated Peer Support, and Data-Driven Monitoring

**Include:**
- Student name: Chu Cheng Qing
- Matric number: A23CS0218
- Programme: Bachelor of Computer Science (Software Engineering)
- Faculty: Faculty of Computing, Universiti Teknologi Malaysia
- Supervisor: Pn. Lizawati Mi Yusuff

**Speaker focus:**
Introduce the project as an enhancement of UTM's existing PsyCare platform.

---

## Slide 2 — Statistic Hook: Why This Problem Matters

**Purpose:**
Start with evidence that mental health support is a real issue in Malaysia and among youth.

**Content to include:**
- NHMS 2023 reported **4.6% depressive symptoms among adults** in Malaysia.
- NHMS 2023 reported **1,000,000 people aged 16 years and above** in Malaysia have depression.
- The number of people with depression **doubled from 2019 to 2023**.
- NHMS 2023 showed younger age groups are more affected, with **7.9% for age 16–19** and **7.6% for age 20–29**.
- MyMHI’23 reported Malaysian youth mental health at a **moderate level**, with an index score of **71.91**.
- A news report on MyMHI’23 stated that **six in ten Malaysian youth aged 15–30** had mild to severe depressive symptoms.

**Suggested visual:**
Use a simple chart:
- Bar chart: depression prevalence by age group from NHMS 2023.
- Or large number cards: “1,000,000”, “2×”, “6 in 10”.

**Speaker focus:**
Emphasize that mental health support systems must move from passive administration to early detection and proactive support.

**Suggested source references:**
- National Health and Morbidity Survey 2023, Ministry of Health Malaysia.
- Malaysian Youth Mental Health Index 2023, IYRES and UNICEF Malaysia.

---

## Slide 3 — Context: Current PsyCare System

**Purpose:**
Explain the existing system before introducing the problem.

**Content to include:**
The current PsyCare system already supports:
- User management
- Appointment booking
- Counsellor scheduling
- Declaration submission
- Self-assessment

However, it mainly works as an administrative tool. It records actions after users submit information, but it does not continuously support or monitor them.

**Suggested visual:**
Show current PsyCare screenshots from the report.

**Speaker focus:**
Make it clear that this project is not replacing PsyCare from zero; it is enhancing the existing system.

---

## Slide 4 — Problem Statement

**Purpose:**
Clearly present the main project problems.

**Content to include:**
Use these problem statements:

1. **Limited appointment continuity**
   - Follow-up appointments are not clearly separated from new appointments.
   - Clients may need to rebook manually and may not get the same counsellor.

2. **No integrated online counselling workflow**
   - Online sessions depend on external tools such as WhatsApp, Gmail, Google Meet, or Webex.
   - Counsellors must manually create and share meeting links.

3. **Manual risk identification**
   - Self-assessment results are stored, but risk levels are not automatically prioritized.
   - Counsellors need to inspect results manually.

4. **Passive support between appointments**
   - Clients receive little or no system support while waiting for their session.
   - This waiting period can become a support gap.

5. **Manual administrative workload**
   - Attendance recording, slot changes, declaration checking, and schedule management still require many manual steps.

**Suggested visual:**
A problem cluster diagram with five pain points.

**Speaker focus:**
The strongest problem is not only “mental health exists”; it is that the system workflow is not proactive enough to respond early.

---

## Slide 5 — Project Aim and Objectives

**Purpose:**
Show that the project direction is clear.

**Project aim:**
To create an intelligent and proactive web-based mental health support system that enhances UTM mental health services by incorporating AI-assisted triage, integrated telemedicine, moderated peer support, automated workflow management, and data-driven emotional monitoring.

**Objectives to include:**
1. Analyse the current PsyCare workflows and identify administrative, clinical monitoring, and usability issues.
2. Design a full-stack architecture using React.js, Laravel, Supabase PostgreSQL, Daily.co WebRTC, and n8n AI workflow orchestration.
3. Develop proposed modules such as smart appointment routing, AI chatbot, emotion tracker, automated risk stratification, forum moderation, educational resources, dynamic slot management, consent gateway, and hybrid attendance tracking.
4. Evaluate the system through component testing, functional testing, security validation, and user acceptance testing.

**Speaker focus:**
Briefly connect each objective to the problems shown earlier.

---

## Slide 6 — Proposed Solution Overview

**Purpose:**
Give the evaluator a full system picture before going into details.

**Content to include:**
PsyCare 2.0 provides:
- Smart appointment and follow-up routing
- Integrated physical and online counselling support
- AI counsellor chatbot for interim support
- Daily emotion tracking
- Automated assessment risk classification
- Counsellor triage dashboard
- Moderated peer support forum
- Educational resource recommendation
- Dynamic slot management
- Declaration consent gateway
- Hybrid attendance tracking using QR and online session logs

**Suggested visual:**
A solution ecosystem map with Client, Counsellor, and Admin in the centre.

**Speaker focus:**
Explain that AI is used as support, not as a replacement for professional counsellors.

---

## Slide 7 — Problem-to-Solution Mapping

**Purpose:**
Make the solution feel directly connected to the identified problems.

**Content to include:**
Use a comparison table:

| Current Limitation | PsyCare 2.0 Improvement |
|---|---|
| Unclear follow-up booking | Smart follow-up routing based on previous counsellor |
| External online session tools | Integrated Daily.co WebRTC session link |
| Manual assessment review | Automated risk stratification and triage dashboard |
| No support while waiting | AI chatbot and daily emotion tracker |
| Manual attendance | QR attendance and webhook-based online attendance |
| Rigid slot management | Dynamic slot creation, bulk schedule generation, CSV upload |
| Hidden/passive declaration | Consent gateway before dashboard access |
| Unsafe unmoderated peer sharing risk | AI-assisted forum moderation |

**Speaker focus:**
This slide should be the “solution is not random” slide.

---

## Slide 8 — Scope of the System

**Purpose:**
Show the system boundary and users.

**Content to include:**
The project scope covers a web application for three user roles:
- Client
- Counsellor / Psychology Officer
- Administrator

Main scope areas:
- Appointment and telemedicine engine
- AI-assisted triage and chatbot
- Assessment, consent, and monitoring infrastructure
- Administrative and scheduling infrastructure
- Knowledge and community ecosystem
- Security and privacy controls

**Suggested visual:**
Three user-role cards with their main functions.

**Speaker focus:**
Explain what is included and avoid making the project sound too broad.

---

## Slide 9 — Current Workflow vs Proposed Workflow

**Purpose:**
Show that you studied the existing process and redesigned it.

**Content to include:**
Use the As-Is and To-Be workflow diagrams from the report.

Recommended diagrams to include:
- As-Is Appointment Procedure
- To-Be Appointment Procedure

**Speaker focus:**
Explain the main transformation:
- From manual appointment approval and external online tools
- To smart routing, AI waiting support, WebRTC meeting generation, and automated attendance support

**Important note:**
Do not present every workflow diagram. Only show the most important workflow that best proves the improvement.

---

## Slide 10 — Methodology

**Purpose:**
Show that the project follows a proper development method.

**Content to include:**
Use Agile methodology.

Mention these phases:
- Requirement gathering
- Sprint planning
- System design
- Implementation
- Testing
- Deployment
- Maintenance

**Suggested visual:**
Agile methodology phase diagram from the report.

**Speaker focus:**
Explain that Agile is suitable because PsyCare 2.0 contains multiple modules that can be developed and refined by sprint.

---

## Slide 11 — Requirement Analysis

**Purpose:**
Show the evaluator that the system requirements were analysed properly.

**Content to include:**
Include:
- Use case diagram for PsyCare 2.0
- Actor roles: Client, Counsellor, Administrator
- Mention the major modules:
  - User management
  - Appointment and scheduling
  - Telemedicine and attendance
  - Declaration
  - Chatbot and tracking
  - Educational resource library
  - Peer support forum
  - Psychometric self-assessment

**Suggested visual:**
Use case diagram from the report.

**Speaker focus:**
Do not explain every use case. Mention that the diagram proves role-based functional coverage.

---

## Slide 12 — Use Case Description / Use Case Specification

**Purpose:**
Show that detailed requirement documentation exists without overloading the evaluator.

**Content to include:**
Use a representative use case such as:
- AS01 Book Appointment
- CT02 Chat with AI Counsellor
- SA01 Take Psychometric Test

For the selected use case, show:
- Use case ID
- Actor
- Brief description
- Preconditions
- Main flow summary
- Alternative flow summary
- Postcondition

**Suggested visual:**
A compact table from the report.

**Speaker focus:**
Explain that the project includes detailed use case documentation, but the presentation only shows a representative sample for clarity.

**Slide title should be simple:**
Use “Use Case Description” or “Use Case Specification”. Do not title it as “One Use Case”.

---

## Slide 13 — System Architecture

**Purpose:**
Show the technical structure of PsyCare 2.0.

**Content to include:**
The architecture should include:
- React.js frontend
- Laravel backend API
- Supabase PostgreSQL database
- n8n workflow automation
- Google Gemini API for AI response and risk analysis
- Daily.co WebRTC for online counselling
- Recharts for dashboard visualisation
- Translation API for bilingual support

**Suggested visual:**
Package diagram / layered architecture diagram from the report.

**Speaker focus:**
Explain the data flow:
Client uses React interface → Laravel handles request → Supabase stores data → n8n and Gemini process AI workflow → results return to counsellor dashboard or client interface.

---

## Slide 14 — Sequence Diagram / Activity Diagram

**Purpose:**
Show that the project includes dynamic system behaviour design.

**Content to include:**
Include a representative diagram from the report, preferably:
- Sequence Diagram for AS01 Book Appointment
- Sequence Diagram for CT02 Chat with AI Counsellor
- Activity Diagram for AS01 Book Appointment
- Activity Diagram for CT02 Chat with AI Counsellor

**Speaker focus:**
Explain only the key flow, not every arrow.

Example explanation for chatbot:
Client sends message → Laravel receives message → n8n workflow triggers → Gemini analyses message → risk flag may be created → response returns to client and counsellor dashboard can view risk context.

**Slide title should be simple:**
Use “Sequence Diagram” or “Activity Diagram”.

---

## Slide 15 — Database Design

**Purpose:**
Show database planning and data structure.

**Content to include:**
Include:
- ERD diagram from the report
- Key entities relevant to the selected flow

Recommended entities to mention:
- users
- appointments
- counsellor_slots
- attendance_records
- psychometric_submissions
- risk_flags
- emotion_logs
- chatbot_sessions
- forum_posts
- resource_library_items

**Suggested visual:**
Use ERD for User, Appointment, Declaration, and Attendance module or ERD for Mental Health Tracking, Risk, and Psychometric Assessment module.

**Speaker focus:**
Explain how the database supports traceability from client activity to counsellor review.

**Slide title should be simple:**
Use “Database Design” or “Entity Relationship Diagram”.

---

## Slide 16 — Important UI Screens

**Purpose:**
Show the evaluator the final/demo interface direction.

**Content to include:**
Show important UI screens only. Recommended UI screens:
- Smart Appointment Page
- AI Counsellor Chatbot Page
- Psychometric Test Page
- View Psychometric Result / Triage Dashboard Page
- Slot Manager Page
- Forum Moderation Page
- Learning Resource Management Page

Group them by user role:

**Client:**
- Book appointment
- Chat with AI counsellor
- Take psychometric test
- View resources / forum

**Counsellor:**
- Review risk results
- View appointment and attendance
- Manage counselling context

**Administrator:**
- Manage slots
- Moderate forum
- Manage learning resources

**Speaker focus:**
Do not describe each screen in detail. Show that the UI supports role separation and critical workflows.

---

## Slide 17 — Security, Privacy, and Non-Functional Requirements

**Purpose:**
Show awareness of mental health data sensitivity.

**Content to include:**
Mention these non-functional requirements:
- Security
- Privacy
- Reliability
- Usability
- Performance
- Maintainability
- Scalability

Specific controls to mention:
- Role-based access control
- Secure authentication
- HTTPS communication
- Database validation
- Transaction rollback for bulk schedule upload
- Secure token generation for QR attendance
- Human counsellor remains final decision-maker
- AI only supports triage and monitoring, not diagnosis

**Speaker focus:**
This is important because the system handles sensitive mental health-related data.

---

## Slide 18 — Demo Flow / System Walkthrough

**Purpose:**
Guide the evaluator on what will be demonstrated.

**Content to include:**
Use a simple demo journey:

1. Client logs in.
2. Client completes declaration if required.
3. Client books appointment.
4. Client chooses physical or online session.
5. Client uses AI chatbot while waiting.
6. Client takes psychometric test.
7. System calculates risk category.
8. Counsellor views triage result.
9. Admin manages slots / forum / learning resources.

**Speaker focus:**
The demo should prove the problem-solution connection, not just show screens.

---

## Slide 19 — Expected Impact

**Purpose:**
Summarize why the system is useful.

**Content to include:**
Expected impact of PsyCare 2.0:
- Reduces repetitive administrative workload
- Improves appointment and counselling continuity
- Supports early identification of high-risk clients
- Provides temporary support while clients wait
- Improves access to online counselling
- Supports safer peer interaction through moderation
- Enables data-driven monitoring for counsellors
- Maintains counsellor authority in final decision-making

**Suggested visual:**
Impact cards: Client, Counsellor, Administrator, UTM.

**Speaker focus:**
Connect the impact back to the opening statistics and current system limitations.

---

## Slide 20 — Conclusion

**Purpose:**
Close the presentation strongly.

**Content to include:**
A concise conclusion:

PsyCare 2.0 enhances UTM’s existing counselling support system by transforming it from a mostly administrative platform into a proactive mental health support system. Through AI-assisted triage, emotion monitoring, telemedicine integration, moderated peer support, automated workflow handling, and role-based dashboards, the system supports clients more continuously while helping counsellors identify urgent cases earlier.

**Final message:**
PsyCare 2.0 does not replace counsellors. It supports counsellors with better information, faster workflows, and earlier risk awareness.

---

# Content Priority Guide

## Must Include

The presentation must include:
- Statistic hook
- Current system context
- Problem statement
- Project aim and objectives
- Proposed solution overview
- Problem-to-solution mapping
- System scope
- Methodology
- Use case diagram
- Use case description / specification sample
- Sequence diagram or activity diagram
- System architecture
- Database design / ERD
- Important UI screens
- Security and privacy considerations
- Demo flow
- Expected impact
- Conclusion

---

## Should Not Overload

Avoid including too many examples from the same category.

Do not include:
- Every use case description
- Every sequence diagram
- Every activity diagram
- Every data dictionary table
- Every UI screenshot
- Long paragraphs copied from the thesis
- Too many technology explanation slides

Instead, show representative evidence that these sections exist.

---

# Suggested Content Emphasis

## Higher Emphasis

Spend more attention on:
- Statistic hook
- Problem statement
- Current PsyCare limitations
- Proposed solution
- Problem-to-solution mapping
- How AI triage helps counsellors
- How the system reduces manual workflow
- How it provides interim support to clients

## Lower Emphasis

Keep these sections short:
- Literature review
- Full methodology explanation
- Long use case details
- Full data dictionary
- All diagrams
- Full technology descriptions

---

# Suggested Script Direction

Use this speaking direction:

1. Start with the mental health statistics.
2. Explain that UTM already has PsyCare, but the current system is mainly administrative.
3. Present the key workflow gaps.
4. Introduce PsyCare 2.0 as a proactive enhancement.
5. Show the system modules and how they solve the gaps.
6. Prove software engineering work through requirements, diagrams, architecture, database, and UI.
7. Explain demo flow.
8. End with expected impact and the counsellor-support message.

---

# Useful Data for Statistic Hook

Use these data points carefully and cite the source in the presentation speaker notes or reference slide.

## NHMS 2023

- Depressive symptoms among adults in Malaysia: **4.6%**.
- Mental health problems among children aged 5–15: **16.5%**.
- Around **1,000,000 people aged 16 and above** in Malaysia have depression.
- Depression doubled from 2019 to 2023.
- Younger age groups are more affected:
  - Age 16–19: **7.9%**
  - Age 20–29: **7.6%**

## MyMHI’23

- Malaysian Youth Mental Health Index 2023 assesses youth mental health using seven domains.
- Reported overall score: **71.91**, interpreted as a moderate level.
- A news report stated that **six in ten Malaysian youth aged 15–30** had mild to severe depressive symptoms.

---

# Suggested Reference Slide Content

Include a final reference slide with these sources:

1. Institute for Public Health, Ministry of Health Malaysia. (2024). *National Health and Morbidity Survey 2023: Key Findings*.
2. Institute for Public Health, Ministry of Health Malaysia. (2024). *NHMS 2023 Fact Sheet: Non-Communicable Diseases and Healthcare Demand*.
3. Institute for Youth Research Malaysia & UNICEF Malaysia. (2024). *Malaysian Youth Mental Health Index 2023*.
4. Bernama. (2024). *Mental Health Index of Malaysian Youth at Moderate Level*.
5. The Star. (2024). *Survey: Majority of Malaysian youth have got the blues*.
6. Chu Cheng Qing. (2026). *PsyCare 2.0: Enhancing UTM Mental Health Services Through AI-Assisted Triage, Moderated Peer Support, and Data-Driven Monitoring*.

---

# Final Content Rule

The presentation should not feel like a thesis pasted into slides. It should feel like a story:

> Real mental health issue → existing system gap → proposed intelligent support system → proof of design work → expected impact.
