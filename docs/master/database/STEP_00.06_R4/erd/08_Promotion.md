# 08 Promotion

Internal and outbound FK edges; exact column list and cardinality in relationship register. External nodes shown as referenced entities.
```mermaid
erDiagram
    academic_years ||--o{ promotion_batches : source_year_id
    academic_years ||--o{ promotion_batches : target_year_id
    result_processing_batches o|--o{ promotion_batches : result_batch_id
    users o|--o{ promotion_batches : approved_by
    schools ||--o{ promotion_batches : school_id
    promotion_batches ||--o{ promotion_class_mappings : batch_id
    classes ||--o{ promotion_class_mappings : source_class_id
    classes o|--o{ promotion_class_mappings : target_class_id
    schools ||--o{ promotion_class_mappings : school_id
    promotion_batches ||--o{ promotion_records : batch_id
    students ||--o{ promotion_records : student_id
    student_enrollments ||--o{ promotion_records : old_enrollment_id
    student_enrollments o|--o{ promotion_records : new_enrollment_id
    class_sections o|--o{ promotion_records : target_class_section_id
    student_operation_receipts o|--o{ promotion_records : operation_receipt_id
    class_subjects o|--o{ promotion_records : target_optional_subject_id
    promotion_records o|--o{ promotion_records : supersedes_record_id
    schools ||--o{ promotion_records : school_id
    promotion_batches ||--o| promotion_roll_rules : batch_id
    schools ||--o{ promotion_roll_rules : school_id
```
