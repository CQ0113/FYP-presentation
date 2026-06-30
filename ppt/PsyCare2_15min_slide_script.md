# PsyCare 2.0 - 15 Minute FYP Presentation Script

Target duration: 15:00  
Deck: `ppt/index.html` / 21 slides  
Speaking style: confident, academic, evaluator-friendly  

Delivery note: this script is written for a live presentation. Do not read every visual detail on the slides. Use the slides as proof while you explain the story: real mental health issue -> existing PsyCare gap -> proactive enhancement -> software engineering evidence -> expected impact.

## Timing Plan

| Slide | Topic | Time |
|---:|---|---:|
| 1 | Title | 0:35 |
| 2 | Statistic hook | 1:00 |
| 3 | Current PsyCare | 0:40 |
| 4 | Problem statement | 1:00 |
| 5 | Aim and objectives | 0:45 |
| 6 | Solution overview | 0:55 |
| 7 | Problem-to-solution mapping | 0:45 |
| 8 | System scope | 0:40 |
| 9 | Workflow redesign | 0:45 |
| 10 | Methodology | 0:35 |
| 11 | Requirement analysis | 0:40 |
| 12 | Use case specification | 0:35 |
| 13 | Package diagram | 1:00 |
| 14 | Sequence diagram | 0:40 |
| 15 | Database design | 0:40 |
| 16 | Important UI screens | 0:35 |
| 17 | Security and privacy | 0:45 |
| 18 | UI showcase | 0:45 |
| 19 | Expected impact | 0:50 |
| 20 | Conclusion | 0:40 |
| 21 | References | 0:10 |
|  | Total | 15:00 |

---

## Slide 1 - Title (0:35)

Good morning everyone. My name is Chu Cheng Qing, and today I will present my Final Year Project, titled PsyCare 2.0: Enhancing UTM Mental Health Services Through AI-assisted Triage, Moderated Peer Support, and Data-driven Monitoring.

This project is based on the existing PsyCare platform used in UTM. The goal is not to replace the current system completely, but to enhance it from a mainly administrative counselling platform into a more proactive support system. I will explain the problem, the proposed solution, the design evidence, and the expected impact for clients, counsellors, administrators, and UTM.

---

## Slide 2 - Statistic Hook (1:00)

I would like to begin with why this project matters. Mental health support is not only a general social issue; it is a real service design issue for institutions such as universities.

Based on NHMS 2023, 4.6 percent of adults in Malaysia reported depressive symptoms, and around one million people aged 16 and above were reported with depression. The number of depression cases also doubled from 2019 to 2023. The younger age groups are especially relevant to a university context, because the prevalence is higher among ages 16 to 19 and 20 to 29.

On top of that, reports on Malaysian youth mental health show that many youths experience mild to severe depressive symptoms. So the key point here is that counselling systems should not only record appointments after students request help. They should also help identify risk earlier, maintain continuity, and support clients while they are waiting for human counselling.

---

## Slide 3 - Current PsyCare System (0:40)

Before introducing PsyCare 2.0, it is important to explain the existing context. UTM already has a PsyCare system. It supports important administrative functions such as user management, appointment booking, declaration submission, counsellor scheduling, and self-assessment.

However, from the analysis in my thesis, the current system mainly acts as a record-keeping and administrative platform. It is useful, but many actions still happen manually or outside the platform. The question I focus on is: after data is recorded, how can the system help counsellors notice urgent cases and support clients more continuously?

---

## Slide 4 - Problem Statement (1:00)

The main problem is not that PsyCare does not exist. The problem is that the current workflow is not proactive enough.

There are five key gaps. First, appointment continuity is limited. Follow-up appointments are not clearly separated from new appointments, so continuation with the same counsellor can become harder to manage.

Second, online counselling is not integrated. Counsellors may need to rely on external tools such as email, WhatsApp, Google Meet, or Webex to create and share meeting links manually.

Third, risk identification is still manual. Self-assessment results can be stored, but the system does not automatically prioritise high-risk cases.

Fourth, there is passive support between sessions. A client may submit an appointment request, but during the waiting period, the system provides limited structured support.

Finally, administrative workload remains high for attendance, slot management, declarations, and schedule changes. These gaps are what PsyCare 2.0 tries to solve.

---

## Slide 5 - Project Aim and Objectives (0:45)

The aim of this project is to create an intelligent and proactive web-based mental health support system for UTM counselling services.

There are four objectives. The first is to analyse the current PsyCare workflows and identify administrative, monitoring, and usability issues. The second is to design a full-stack architecture using React, Laravel, Supabase PostgreSQL, Daily.co, and n8n. The third is to develop the proposed modules, including smart appointment routing, AI chatbot, emotion tracking, risk stratification, forum moderation, slot management, consent, and attendance. The fourth is to evaluate the system through component testing, functional testing, security validation, and user acceptance testing.

In short, the objectives move from analysis, to design, to development, and finally to evaluation.

---

## Slide 6 - Proposed Solution Overview (0:55)

This slide shows the overall solution picture. PsyCare 2.0 is designed as a coordinated support ecosystem for three main roles: client, counsellor, and administrator.

For clients, the system supports appointment booking, AI chatbot support, daily emotion tracking, psychometric tests, resources, and peer support. For counsellors, the system provides risk dashboards, client context, appointment details, attendance records, and follow-up support. For administrators, it supports slot management, declarations, resource management, forum moderation, and operational records.

The important principle is shown in the middle: AI supports, but humans decide. The AI features are not intended to diagnose clients or replace counsellors. They are used to assist triage, highlight possible risk signals, and reduce repetitive work so that counsellors can focus on professional judgement.

---

## Slide 7 - Problem-to-Solution Mapping (0:45)

This slide is the evidence that the solution features are not random. Each feature is mapped directly to a limitation found in the current workflow.

For example, unclear follow-up booking is addressed through smart follow-up routing based on the previous counsellor. External online session tools are addressed through integrated Daily.co WebRTC session links. Manual assessment review is addressed through automated risk stratification and a triage dashboard.

The same idea applies to waiting-period support, attendance, and peer forum safety. The AI chatbot and emotion tracker provide interim support, QR and webhook-based attendance reduce manual checking, and AI-assisted forum moderation reduces the risk of unsafe peer sharing.

So the project is not simply adding technology. It is redesigning workflow pain points into system features.

---

## Slide 8 - Scope of the System (0:40)

The scope of PsyCare 2.0 is based on three user roles: client, counsellor, and administrator.

Clients can book sessions, access interim AI support, log emotions, complete assessments, and access resources or peer support. Counsellors can review risk results, see client context, monitor attendance, and support follow-up continuity. Administrators can manage slots, declarations, resources, forum moderation, and operational records.

Technically, the scope includes the appointment and telemedicine engine, AI-assisted triage and chatbot, assessment and monitoring infrastructure, security and privacy controls, and role-based dashboards. This keeps the project broad enough to solve the real workflow problem, but still structured around clear system boundaries.

---

## Slide 9 - Current Workflow vs Proposed Workflow (0:45)

This slide shows the workflow redesign. In my thesis, I analysed the existing As-Is workflows and proposed To-Be workflows. Here I focus on the client navigation and appointment flow because it best represents the improvement.

The current process depends heavily on manual approval, manual follow-up handling, and external tools for online sessions. In the proposed workflow, the system distinguishes between new booking and follow-up booking, helps route the client to the correct context, and supports online meeting generation inside the platform.

Another important improvement is that the client is not left unsupported while waiting. The chatbot and emotion log can produce useful context before the counsellor reviews the case.

---

## Slide 10 - Methodology (0:35)

For methodology, I selected Agile because PsyCare 2.0 is modular. It contains appointment, chatbot, emotion tracker, assessment, forum, resource, attendance, and administration modules. These modules can be planned, implemented, tested, and improved in sprints.

The methodology starts with requirement gathering, then sprint planning and system design, followed by implementation, testing, deployment, and maintenance. This approach fits the project because requirements can be refined based on workflow evidence and user role needs.

---

## Slide 11 - Requirement Analysis (0:40)

This slide shows the use case diagram as requirement evidence. The purpose is not to explain every use case one by one, because that would take too long. Instead, the diagram shows that the system functions are analysed across all major roles.

The main modules include user management, appointment and scheduling, telemedicine and attendance, declaration and consent, chatbot and tracking, educational resources, peer support forum, and psychometric self-assessment.

This proves that the project is not only a UI idea. It has a defined functional model that connects users, actions, and system responsibilities.

---

## Slide 12 - Use Case Specification (0:35)

After the general use case diagram, this slide shows a detailed representative use case: AS01 Book Appointment.

The purpose of this slide is to show the depth of requirement documentation. In the report, the use case specification includes the actor, goal, preconditions, main flow, alternative flow, exception handling, postconditions, and acceptance criteria.

For example, booking an appointment is not only about submitting a form. The system must validate the client context, session type, available slot, declaration linkage, and meeting link condition if the session is online. This helps ensure the design is implementable and testable.

---

## Slide 13 - Package Diagram (1:00)

This is the architecture slide, represented through the package diagram from the thesis. The left side shows the original package diagram, while the right side summarises it in a clearer layer-by-layer structure.

The flow starts from the users: client, administrator, and counsellor. They access the system through the web browser, which opens the Inertia React views. These views form the presentation layer for different portals.

Then, requests go through the Laravel routing layer and are handled by controllers and feature modules in the application layer. These modules include user management, appointment scheduling, telemedicine and attendance, declaration, chatbot and tracking, resource library, forum, and psychometric self-assessment.

Below that, the service layer handles integrations such as meeting link services, CSV import, notifications, AI counsellor service, forum safety review, and QR or file storage. The model layer manages business records, and the data layer stores them in Supabase PostgreSQL. Finally, external services such as storage, email, online meeting, and AI or NLP screening support the platform.

So this diagram shows that PsyCare 2.0 is designed as a layered full-stack system, not just a collection of screens.

---

## Slide 14 - Sequence Diagram (0:40)

This slide shows the dynamic behaviour of AS01 Book Appointment. Again, I will not explain every arrow. The key idea is how the booking process connects the interface, backend logic, database, and meeting service.

The client opens the smart appointment form and chooses the booking type. The system loads the profile and available slots, then validates the request. If the request is valid, it creates the appointment and connects it with the relevant declaration record. If the session is online, the system also generates and stores the meeting link.

This sequence diagram proves that the workflow has been considered from user action to system processing and data persistence.

---

## Slide 15 - Database Design (0:40)

The database design supports traceability from client activity to counsellor review. The thesis breaks the ERD into several diagrams because the system has many modules.

In this slide, the key entities include users, appointments, counsellor slots, attendance records, psychometric submissions, risk flags, emotion logs, chatbot sessions, forum posts, and resource library items.

This structure is important because mental health support is not a single isolated action. A counsellor may need to understand appointment history, assessment results, emotion logs, risk flags, and attendance records together. The database therefore supports both operational workflow and monitoring signals while preserving role boundaries.

---

## Slide 16 - Important UI Screens (0:35)

This slide shows implementation evidence through selected UI screens. The screens are grouped by workflow and role rather than shown as random pages.

For the client side, the important screens include smart appointment booking and chatbot support. For the counsellor side, the dashboard focuses on triage and psychometric results. For the administrator side, the screens include slot management, forum moderation, and learning resource management.

The main point is that the requirements and workflows are being translated into usable interfaces for each role.

---

## Slide 17 - Security, Privacy, and Non-Functional Requirements (0:45)

Because this system handles sensitive mental-health-related information, non-functional requirements are very important.

The design includes role-based access control, secure authentication, HTTPS communication, database validation, and secure QR attendance tokens. For reliability, transaction rollback is considered for bulk schedule uploads, and state changes must be validated to protect data integrity.

There is also an AI governance principle. AI can support triage, moderation, and monitoring, but it does not diagnose clients and does not replace counsellor decision-making. This is important because the system must support professional judgement, not automate it blindly.

---

## Slide 18 - UI Showcase (0:45)

Instead of doing a live demo in this presentation, this slide gives an overview of the implemented UI based on user roles.

On the left, the client support surface shows appointment booking and AI chatbot interaction. In the middle, the counsellor triage surface shows how counsellors can review psychometric results and client risk context. On the right, the administration surface shows operational tools such as slot management, forum moderation, and learning resource management.

This is important because the system is not only designed technically. It also separates responsibilities clearly. Each role sees the functions that are relevant to their work, which improves usability and reduces confusion.

---

## Slide 19 - Expected Impact (0:50)

The expected impact can be summarised across four groups.

For clients, PsyCare 2.0 provides more continuous support before, during, and after counselling sessions. For counsellors, it gives earlier awareness of high-risk clients and better context before intervention. For administrators, it reduces repetitive scheduling, attendance, moderation, and resource management tasks. For UTM, it creates a stronger digital counselling support infrastructure.

Most importantly, the system makes urgent signals easier to notice while preserving counsellor authority. This connects back to the opening problem: mental health services cannot stay passive when risk may increase during the waiting period.

---

## Slide 20 - Conclusion (0:40)

To conclude, PsyCare 2.0 enhances the existing UTM PsyCare platform by transforming it from a mainly administrative system into a more proactive mental health support system.

The project addresses workflow gaps through smart appointment routing, integrated telemedicine, AI-assisted triage, daily emotion monitoring, moderated peer support, automated attendance, and role-based dashboards.

The final message is that PsyCare 2.0 does not replace counsellors. It supports counsellors with better information, faster workflows, and earlier risk awareness, while giving clients more continuous support throughout the counselling journey.

---

## Slide 21 - References (0:10)

These are the main sources used for the presentation, including NHMS 2023, Malaysian youth mental health references, and my thesis report. Thank you. I am ready for questions.

