# R2 ERD — domain diagrams

Eight Mermaid ERD source diagrams plus full relationship CSV. Parent cardinality default 0..N unless verified one-to-one; partial/interval uniqueness separately documented. Mermaid source is not a PostgreSQL test.

- [01_Core_Configuration](erd/01_Core_Configuration.md)
- [02_Identity_CMS](erd/02_Identity_CMS.md)
- [03_Student_Academic](erd/03_Student_Academic.md)
- [04_Staff_HR](erd/04_Staff_HR.md)
- [05_Admission](erd/05_Admission.md)
- [06_Routine_Question](erd/06_Routine_Question.md)
- [07_Exam_Result_Document](erd/07_Exam_Result_Document.md)
- [08_Promotion](erd/08_Promotion.md)

## Rendered SVG reference diagrams

SVGs show non-tenant FK edges for readability (arrows child → parent), not complete physical cardinalities. Exact FK targets and cardinalities: relationship CSV and Mermaid source. Dotted gray nodes are referenced-only in the displayed domain.

- [01 Core Configuration — SVG](erd/01_Core_Configuration.svg) · [Graphviz source](erd/01_Core_Configuration.dot)
- [02 Identity CMS — SVG](erd/02_Identity_CMS.svg) · [Graphviz source](erd/02_Identity_CMS.dot)
- [03 Student Academic — SVG](erd/03_Student_Academic.svg) · [Graphviz source](erd/03_Student_Academic.dot)
- [04 Staff HR — SVG](erd/04_Staff_HR.svg) · [Graphviz source](erd/04_Staff_HR.dot)
- [05 Admission — SVG](erd/05_Admission.svg) · [Graphviz source](erd/05_Admission.dot)
- [06 Routine Question — SVG](erd/06_Routine_Question.svg) · [Graphviz source](erd/06_Routine_Question.dot)
- [07 Exam Result Document — SVG](erd/07_Exam_Result_Document.svg) · [Graphviz source](erd/07_Exam_Result_Document.dot)
- [08 Promotion — SVG](erd/08_Promotion.svg) · [Graphviz source](erd/08_Promotion.dot)
