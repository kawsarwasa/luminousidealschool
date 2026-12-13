# 01 Core Configuration

Internal and outbound FK edges; exact column list and cardinality in relationship register. External nodes shown as referenced entities.
```mermaid
erDiagram
    education_boards o|--o{ schools : board_id
    media_files o|--o{ schools : logo_id
    media_files o|--o{ schools : seal_id
    schools ||--o{ media_files : school_id
    school_mediums o|--o{ school_settings : default_medium_id
    shifts o|--o{ school_settings : default_shift_id
    exam_rule_profiles o|--o{ school_settings : default_exam_rule_id
    schools ||--o| school_settings : school_id
    schools ||--o{ academic_years : school_id
    schools ||--o{ school_mediums : school_id
    academic_years ||--o{ working_days : academic_year_id
    schools ||--o{ working_days : school_id
    academic_years ||--o{ school_holidays : academic_year_id
    schools ||--o{ school_holidays : school_id
    academic_years ||--o{ period_settings : academic_year_id
    shifts o|--o{ period_settings : shift_id
    schools ||--o{ period_settings : school_id
    schools ||--o{ grading_scales : school_id
    grading_scales ||--o{ grading_scale_versions : scale_id
    schools ||--o{ grading_scale_versions : school_id
    grading_scale_versions ||--o{ grading_scale_classes : scale_version_id
    classes ||--o{ grading_scale_classes : class_id
    schools ||--o{ grading_scale_classes : school_id
    grading_scale_versions ||--o{ grade_rules : scale_version_id
    schools ||--o{ grade_rules : school_id
    media_files o|--o{ document_templates : seal_file_id
    document_template_families ||--o{ document_templates : family_id
    schools ||--o{ document_templates : school_id
    staff ||--o{ authorized_signatures : staff_id
    designations ||--o{ authorized_signatures : designation_id
    media_files ||--o{ authorized_signatures : file_id
    schools ||--o{ authorized_signatures : school_id
    document_templates ||--o{ document_template_signatures : template_id
    authorized_signatures ||--o{ document_template_signatures : signature_id
    schools ||--o{ document_template_signatures : school_id
    users ||--o{ configuration_versions : approved_by
    configuration_change_requests o|--o{ configuration_versions : change_request_id
    schools ||--o{ configuration_versions : school_id
    users o|--o{ critical_events : actor_id
    schools ||--o{ critical_events : school_id
    classes ||--o{ grading_default_assignments : class_id
    grading_scale_versions ||--o{ grading_default_assignments : scale_version_id
    schools ||--o{ grading_default_assignments : school_id
    schools ||--o{ document_template_families : school_id
    configuration_versions o|--o{ configuration_change_requests : base_version_id
    users o|--o{ configuration_change_requests : submitted_by
    users o|--o{ configuration_change_requests : approved_by
    schools ||--o{ configuration_change_requests : school_id
    configuration_change_requests ||--o{ configuration_change_actions : change_request_id
    users o|--o{ configuration_change_actions : actor_id
    schools ||--o{ configuration_change_actions : school_id
    users o|--o{ event_outbox : actor_id
    schools ||--o{ event_outbox : school_id
    event_outbox ||--o{ event_deliveries : event_id
    schools ||--o{ event_deliveries : school_id
    schools ||--o| document_number_sequences : school_id
    issued_id_cards o|--o{ document_issue_receipts : id_card_id
    marksheets o|--o{ document_issue_receipts : marksheet_id
    admit_cards o|--o{ document_issue_receipts : admit_card_id
    users ||--o{ document_issue_receipts : issued_by
    schools ||--o{ document_issue_receipts : school_id
```
