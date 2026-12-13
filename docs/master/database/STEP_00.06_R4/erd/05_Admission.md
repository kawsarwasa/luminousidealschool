# 05 Admission

Internal and outbound FK edges; exact column list and cardinality in relationship register. External nodes shown as referenced entities.
```mermaid
erDiagram
    academic_years ||--o{ admission_sessions : academic_year_id
    schools ||--o{ admission_sessions : school_id
    admission_sessions ||--o{ admission_class_capacity : session_id
    class_sections ||--o{ admission_class_capacity : class_section_id
    schools ||--o{ admission_class_capacity : school_id
    admission_sessions ||--o{ admission_applications : session_id
    classes ||--o{ admission_applications : applied_class_id
    school_mediums o|--o{ admission_applications : medium_id
    shifts o|--o{ admission_applications : shift_id
    students o|--o{ admission_applications : existing_student_id
    sections o|--o{ admission_applications : preferred_section_id
    academic_groups o|--o{ admission_applications : preferred_group_id
    class_subjects o|--o{ admission_applications : preferred_optional_subject_id
    schools ||--o{ admission_applications : school_id
    admission_applications ||--o| admission_application_profiles : application_id
    media_files o|--o{ admission_application_profiles : photo_id
    schools ||--o{ admission_application_profiles : school_id
    admission_applications ||--o{ admission_application_guardians : application_id
    schools ||--o{ admission_application_guardians : school_id
    admission_applications ||--o{ admission_documents : application_id
    media_files ||--o{ admission_documents : file_id
    admission_documents o|--o{ admission_documents : supersedes_document_id
    schools ||--o{ admission_documents : school_id
    admission_applications ||--o{ admission_decisions : application_id
    users ||--o{ admission_decisions : decided_by
    admission_decisions o|--o{ admission_decisions : prior_decision_id
    schools ||--o{ admission_decisions : school_id
    admission_applications ||--o| admission_enrollments : application_id
    students ||--o{ admission_enrollments : student_id
    student_enrollments ||--o| admission_enrollments : enrollment_id
    admission_placement_plans ||--o{ admission_enrollments : placement_plan_id
    schools ||--o{ admission_enrollments : school_id
    admission_applications ||--o{ admission_tracking_tokens : application_id
    schools ||--o{ admission_tracking_tokens : school_id
    schools ||--o| admission_code_sequences : school_id
    admission_applications ||--o{ admission_reviews : application_id
    admission_documents o|--o{ admission_reviews : document_id
    students o|--o{ admission_reviews : candidate_student_id
    admission_applications o|--o{ admission_reviews : candidate_application_id
    media_files o|--o{ admission_reviews : evidence_file_id
    users ||--o{ admission_reviews : reviewed_by
    schools ||--o{ admission_reviews : school_id
    admission_applications ||--o{ admission_placement_plans : application_id
    class_sections ||--o{ admission_placement_plans : class_section_id
    class_subjects o|--o{ admission_placement_plans : optional_class_subject_id
    users ||--o{ admission_placement_plans : reviewed_by
    schools ||--o{ admission_placement_plans : school_id
    admission_applications ||--o{ admission_seat_reservations : application_id
    admission_sessions ||--o{ admission_seat_reservations : session_id
    class_sections ||--o{ admission_seat_reservations : class_section_id
    admission_placement_plans ||--o{ admission_seat_reservations : placement_plan_id
    schools ||--o{ admission_seat_reservations : school_id
    admission_applications ||--o{ admission_public_submission_evidence : application_id
    schools ||--o{ admission_public_submission_evidence : school_id
```
