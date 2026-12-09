# M02 — Content Management System | Final Module Specification

**Project:** Luminous Ideal School — School & College Management System  
**Roadmap:** Phase 00 / STEP 00.02 (M01–M05 requirements review)  
**Version:** 1.0 | **Date:** 08 December 2026 | **Package:** Basic only  
**Status:** Compiled from owner-approved M02 decisions; final document acceptance pending. Requirements/design only; no implementation or migration.

## 1. Purpose, scope and sources

Allow authorized institution staff to manage public website content without coding. M02 owns editorial content and its publication workflow, not academic master records. M01 consumes authorized published content; M04 owns institution configuration; M05 owns identity and permissions; M07/M08 own staff records; M12 owns academic master data. M03 consumes permission-aware CMS activity and counts.

Inherited approved scope: Kindergarten, primary, secondary, HSC college, school & college; Bangla Version, English Version and English Medium may coexist. One effective student enrollment per academic year, one teacher profile with multiple teaching assignments, optional Section/Shift and conditional Group. Website language is independent of academic medium. One Basic package, 27 modules; M16 Printable ID Card replaces RFID. Excluded functions remain excluded per M01 and STEP 00.01 Revision 03; public facility descriptions do not activate excluded management modules. Deployment model pending.

Sources: `School_Management_Master_Plan(1).md` Master SRS M02 lines 33–50; M01 15–31; M03 51–67; M04 69–85; M05 87–103; M07/M08 123–157; M12 213–229; DB draft media_files 554–566, critical_events 922–935, CMS tables 940–1163. `M01_Public_Website_Final_Specification_V1.0.md` (accepted) and owner-approved M02 revisions in conversation govern subsequent changes. `STEP_00_01_Revision_03_Documentation.zip` provides scope overlay. Existing UI reference: [dashboard.html](https://github.com/kawsarwasa/luminousidealschool/blob/main/dashboard.html) (source inspected, blob SHA 19da80880d74047c9958117703acfd209f2c9422); [index.html](https://github.com/kawsarwasa/luminousidealschool/blob/main/index.html) (existing approved public prototype). No pixel-perfect browser verification is claimed. This specification is an approved-decision overlay, not a replacement for the entire baseline SRS.

## 2. Approved function list

| ID | Function | Purpose |
| --- | --- | --- |
| CMS-F01 | Page Management | Create/edit/delete content pages and URL slugs |
| CMS-F02 | Banner & Slider | Image, headings, buttons, display order |
| CMS-F03 | Notice Management | Create/edit/publish/unpublish notices |
| CMS-F04 | Notice Category | Create and manage categories |
| CMS-F05 | Menu Management | Navigation and submenu tree |
| CMS-F06 | Photo Gallery | Albums, images and captions |
| CMS-F07 | Video Gallery | Video URL, title and thumbnail |
| CMS-F08 | Principal's Message | Principal profile/photo/message |
| CMS-F09 | Chairman's Message | Chairman profile/photo/message |
| CMS-F10 | Committee Management | Public member introductions only |
| CMS-F11 | Teacher Public Profile | Control teacher publication visibility |
| CMS-F12 | Employee Public Profile | Control employee publication visibility |
| CMS-F13 | Achievement Management | Publish achievements |
| CMS-F14 | Facilities Management | Publish facilities descriptions |
| CMS-F15 | Download Management | Publish authorized documents |
| CMS-F16 | Homepage Section Control | Toggle and reorder optional sections |
| CMS-F17 | Media Library | Upload, search, select and reuse files |
| CMS-F18 | Content Publication | Draft, preview, publish, unpublish |
| CMS-F19 | Scheduled Publication | Publish and expire at specified times |
| CMS-F20 | SEO Management | SEO title, description and slug |
| CMS-F21 | Search & Filter | Find CMS content |
| CMS-F22 | Multilingual Content | Bangla/English editorial content |
| CMS-F23 | Testimonials | Publish consented parent statements |
| CMS-F24 | FAQ Management | Manage questions and answers |
| CMS-F25 | Event Highlights | Publish institution events |

## 3. Page inventory, structure, outputs, wireframes and database mapping

24 reusable templates; add/edit variants share forms. Principal data sources below are not exhaustive joins. Version/publication services apply to publishable content. All pages use the existing dashboard shell; the ordered layout below is the textual wireframe specification.

| ID | Page | Ordered layout/actions | Admin output | Principal tables |
| --- | --- | --- | --- | --- |
| CMS-P01 | CMS Overview | KPI cards → quick actions → recent activity → publication status | Counts by status, recent activity | cms_content_items, critical_events |
| CMS-P02 | Page List | Search/status → table → add/edit/preview/delete → pagination | Title, slug, status, creator, last updated | cms_pages |
| CMS-P03 | Page Editor | Bangla/English tabs → title/slug/cover → rich text → SEO → draft/preview/publish | Content/SEO preview, validation, save confirmation | cms_pages, cms_content_versions |
| CMS-P04 | Banner & Slider | Image cards/preview → reusable add/edit form → reorder → publish | Image, heading, order, status | cms_banners, media_files |
| CMS-P05 | Notice List | Search/category/date/status → table → add/edit/preview/publish | Title, category, publish/expiry date, status | cms_notices, cms_categories |
| CMS-P06 | Notice Editor | Title/category → rich text → attachments → schedule/expiry → preview/publish | Notice preview, attachment list, schedule | cms_notices, notice_attachments |
| CMS-P07 | Category Management | Search/type → list → add/edit modal → archive | Name, type, count, status | cms_categories |
| CMS-P08 | Menu Management | Menu tree → parent/target editor → reorder → save/publish | Tree, parent, submenu, order, visibility | cms_menus |
| CMS-P09 | Photo Album List | Album grid/cover → create/edit form → publication | Name, cover, photo count, status | cms_albums |
| CMS-P10 | Album Details | Upload multiple images → grid → caption/order/remove | Images, captions, order | cms_gallery_items, media_files |
| CMS-P11 | Video Gallery | Thumbnail cards → title/URL editor → preview/publish | Thumbnail, title, video preview, status | cms_videos |
| CMS-P12 | Messages | Principal/Chairman selection → name/designation/photo → message editor → publish | Name, designation, photo, message preview | cms_messages |
| CMS-P13 | Committee Members | Search → member list/photo → add/edit/reorder | Name, designation, photo, order | cms_committee_members |
| CMS-P14 | Teacher Public Profiles | Search/medium/subject → linked staff list → public visibility/preview | Teacher ID, name, designation, assigned media/subjects, visibility | staff, teachers, teacher_assignments, staff_public_profiles |
| CMS-P15 | Employee Public Profiles | Search/designation → linked staff list → public visibility/preview | Employee ID, name, designation, photo, visibility | staff, employees, staff_public_profiles |
| CMS-P16 | Achievements | Cards/list → title/date/image/description editor → publish | Title, image, date, description, status | cms_achievements |
| CMS-P17 | Facilities | Cards/list → title/image/description/order editor → publish | Title, image, description, status | cms_facilities |
| CMS-P18 | Download Management | Search/category/status → file list → title/file picker → publish | Title, file type/size, category, status | cms_downloads, media_files, cms_categories |
| CMS-P19 | Homepage Sections | Section list → toggle/reorder → preview/save | Section name, visibility, order, homepage preview | cms_home_sections |
| CMS-P20 | Media Library | Upload/search/type filter → grid/list → details/usage/delete | Preview, filename, size, type, date, usage references | media_files, cms_version_media_refs |
| CMS-P21 | Publication Management | Draft/published/scheduled/expired tabs → content type/search → preview/history/authorized actions | Type, title, creator, schedule, status | cms_content_items, cms_content_versions, cms_publication_schedules |
| CMS-P22 | Testimonials | Statement list/editor → identity/photo/statement → consent → publish | Name, photo, statement, consent/publication status | cms_testimonials |
| CMS-P23 | FAQ Management | Search/status → question list → add/edit question/answer/order → publish | Question, answer, order, status | cms_faqs |
| CMS-P24 | Event Highlights | Event cards/list → title/date/cover/description editor → publish | Title, image, date, description, status | cms_events |

### 3.1 Sidebar navigation

CMS Overview; Pages & Navigation (All Pages, Menu Management, Homepage Sections); Banner & Notices (Banner & Slider, All Notices, Categories); Gallery & Media (Photo Albums, Video Gallery, Media Library); Institution Content (Messages, Committee, Achievements, Facilities, Event Highlights); Public Profiles (Teacher, Employee); Additional Content (Downloads, Testimonials, FAQ); Publication Management (Draft, Published, Scheduled, Expired). Publication tabs share CMS-P21. Editors are reachable from list actions, not separate sidebar entries. SEO resides in Page Editor. Modal/dialog use: banner/category add/edit, delete confirmation, media picker; schedule and language tabs are part of the corresponding editor. Protect system routes and functions; dynamic content pages may be added.

## 4. Approved input specification

R required; O optional; C conditional; A automatic/read-only. Required rules apply when relevant; publication-only validation is noted. The 96 IDs describe reusable fields, not 96 inputs on one form. Defaults are approved design defaults; backend validates them. Common language/publication/metadata fields apply where relevant. Exact column-level mappings and types are deferred to STEP 00.06; the tables in section 3 are the approved page-level mapping.

| Field ID | Field | Input type | Requirement/default |
| --- | --- | --- | --- |
| CMS-IN-001 | Page Title (Bangla) | Text | R |
| CMS-IN-002 | Page Title (English) | Text | O |
| CMS-IN-003 | Content (Bangla) | Rich text | R |
| CMS-IN-004 | Content (English) | Rich text | O |
| CMS-IN-005 | URL Slug | Text | A/editable |
| CMS-IN-006 | Cover Image | Media picker | O |
| CMS-IN-007 | SEO Title | Text | O |
| CMS-IN-008 | SEO Description | Textarea | O |
| CMS-IN-009 | Publication Status | Dropdown | R; draft |
| CMS-IN-010 | Banner Image | Image picker | R |
| CMS-IN-011 | Heading | Text | O |
| CMS-IN-012 | Subtitle | Textarea | O |
| CMS-IN-013 | Button Text | Text | O |
| CMS-IN-014 | Button URL | URL/page picker | C |
| CMS-IN-015 | Display Order | Number | 0 |
| CMS-IN-016 | Status | Dropdown | draft |
| CMS-IN-017 | Notice Title | Text | R |
| CMS-IN-018 | Description | Rich text | C |
| CMS-IN-019 | Category | Dropdown | O |
| CMS-IN-020 | Attachments | Multiple upload | C |
| CMS-IN-021 | Publish Date & Time | Datetime | O; R when scheduled |
| CMS-IN-022 | Expiry Date & Time | Datetime | O |
| CMS-IN-023 | Publication Status | Dropdown | draft |
| CMS-IN-024 | Category Name | Text | R |
| CMS-IN-025 | Category Type | Dropdown | R; Notice/Download |
| CMS-IN-026 | Category Status | Dropdown | active |
| CMS-IN-027 | Menu Label | Text | R |
| CMS-IN-028 | Menu Target | Page picker/URL | R; parent-only case per baseline |
| CMS-IN-029 | Parent Menu | Dropdown | O |
| CMS-IN-030 | Display Order | Number | 0 |
| CMS-IN-031 | Menu Visibility | Toggle | on |
| CMS-IN-032 | Album Name | Text | R |
| CMS-IN-033 | Album Description | Textarea | O |
| CMS-IN-034 | Album Cover | Image picker | O |
| CMS-IN-035 | Gallery Images | Multiple upload | R for gallery image entry |
| CMS-IN-036 | Image Caption | Text | O |
| CMS-IN-037 | Image Display Order | Number | 0 |
| CMS-IN-038 | Video Title | Text | R |
| CMS-IN-039 | Video URL | URL | R |
| CMS-IN-040 | Video Thumbnail | Image picker | O |
| CMS-IN-041 | Publication Status | Dropdown | draft |
| CMS-IN-042 | Message Type | Principal/Chairman | R |
| CMS-IN-043 | Name | Text | R |
| CMS-IN-044 | Designation | Text | R |
| CMS-IN-045 | Photo | Image picker | O |
| CMS-IN-046 | Message | Rich text | R |
| CMS-IN-047 | Committee Member Name | Text | R |
| CMS-IN-048 | Committee Designation | Text | R |
| CMS-IN-049 | Member Photo | Image picker | O |
| CMS-IN-050 | Display Order | Number | 0 |
| CMS-IN-051 | Staff Reference | Existing record | R |
| CMS-IN-052 | Name | Read-only | A |
| CMS-IN-053 | Designation | Read-only | A |
| CMS-IN-054 | Assigned Medium/Version | Read-only | A |
| CMS-IN-055 | Assigned Subjects | Read-only | A |
| CMS-IN-056 | Public Biography | Textarea | O |
| CMS-IN-057 | Public Photo | Image picker | O |
| CMS-IN-058 | Public Visibility | Toggle | off |
| CMS-IN-059 | Content Type | Selected module | A |
| CMS-IN-060 | Title | Text | R |
| CMS-IN-061 | Description | Rich text | R |
| CMS-IN-062 | Image | Media picker | O |
| CMS-IN-063 | Event/Achievement Date | Date | C |
| CMS-IN-064 | Display Order | Number | 0 |
| CMS-IN-065 | Publication Status | Dropdown | draft |
| CMS-IN-066 | File Title | Text | R |
| CMS-IN-067 | Downloadable File | File picker | R |
| CMS-IN-068 | Category | Dropdown | O |
| CMS-IN-069 | File Description | Textarea | O |
| CMS-IN-070 | Media File | File upload | R |
| CMS-IN-071 | Alternative Text | Text | O |
| CMS-IN-072 | File Name | Read-only | A |
| CMS-IN-073 | File Size | Read-only | A |
| CMS-IN-074 | File Type | Read-only | A |
| CMS-IN-075 | Section Key | System defined | A |
| CMS-IN-076 | Section Visibility | Toggle | on |
| CMS-IN-077 | Section Order | Drag/drop or accessible reorder | R |
| CMS-IN-078 | Testimonial Name | Text | R |
| CMS-IN-079 | Public Identity | Text | O |
| CMS-IN-080 | Testimonial Photo | Image picker | O |
| CMS-IN-081 | Testimonial Content | Textarea | R |
| CMS-IN-082 | Publication Consent | Checkbox | R before publish |
| CMS-IN-083 | FAQ Question | Text | R |
| CMS-IN-084 | FAQ Answer | Rich text | R |
| CMS-IN-085 | Display Order | Number | 0 |
| CMS-IN-086 | Publication Status | Dropdown | draft |
| CMS-IN-087 | Search Keyword | Search | O |
| CMS-IN-088 | Status Filter | Dropdown | O |
| CMS-IN-089 | From Date | Date | O |
| CMS-IN-090 | To Date | Date | O |
| CMS-IN-091 | Content Language | Language tab | Bangla default |
| CMS-IN-092 | Created By | Session user | A |
| CMS-IN-093 | Updated By | Session user | A |
| CMS-IN-094 | Institution ID | System reference | A |
| CMS-IN-095 | Publication Date | Timestamp | A |
| CMS-IN-096 | Published By | Session user | A |

### 4.1 Field groups and validation

CMS-P03 001–009; P04 010–016; P06 017–023; P07 024–026; P08 027–031; P09/P10 032–037; P11 038–041; P12 042–046; P13 047–050; P14/P15 051–058; P16/P17/P24 059–065; P18 066–069; P20 070–074; P19 075–077; P22 078–082; P23 083–086. Common 087–096 used where applicable. List/overview/publication pages use applicable search filters, read-only fields and authorized actions; not duplicate editors. Subject and medium filter options come from M04/M12 and actual teacher assignments. Employee-only forms hide inapplicable teaching fields.

Validate required fields, same-school unique slug, safe URL, genuine file type/content and size, nonnegative order, valid schedule/expiry (expiry after publication), sanitized rich text, permissions and staff references. Notice needs description or attachment at publication. Header/footer/system functions protected. Parent-only menu target exception retained from baseline cms_menus. Specific file limits, allowlists, bilingual storage shapes and validation details await technical design.

## 5. Output specification and monitoring

Admin outputs are defined for all 24 pages in section 3. Each publishable record exposes creator, status, update/publication information and preview as permitted. The public output is not a copy of an unapproved draft. M01 uses the latest authorized current published snapshot, with effective schedule/expiry and staff visibility checks. Inactive staff hidden; one teacher profile across all media. Public output never includes private editorial metadata, unapproved attachments or confidential staff details.

| Output ID | Report/list | Contents |
| --- | --- | --- |
| CMS-OUT-001 | Content Summary | Counts by content type and status |
| CMS-OUT-002 | Published Content List | Published records and publication date |
| CMS-OUT-003 | Draft Content List | Unpublished or pending edited content |
| CMS-OUT-004 | Scheduled Content List | Planned publication time |
| CMS-OUT-005 | Expired Content List | Expired content |
| CMS-OUT-006 | Media Usage List | Where a file is referenced |
| CMS-OUT-007 | Recent Activity | Actor, action, time within permission scope |
| CMS-OUT-008 | Public Profile List | Published and hidden staff profiles |

These eight outputs are embedded in existing CMS pages, not eight additional report pages. Counts should distinguish current public state from pending revisions (see design review notes). Show clear success/error, loading/empty states and school-configured dates/language. Responsive lists/forms, permission-aware actions and previews using the existing homepage design.

## 6. Approved business rules (Revision 01)

| Rule ID | Approved rule |
| --- | --- |
| CMS-BR-001 | New content defaults to Draft. |
| CMS-BR-002 | Draft content is not visible on the public website. |
| CMS-BR-003 | Validate required fields before publication. |
| CMS-BR-004 | Only users with Publish permission may publish. |
| CMS-BR-005 | Preview is available before publication. |
| CMS-BR-006 | Changes to published content require republication. |
| CMS-BR-007 | Previous published content remains visible until the new revision is authorized and published. |
| CMS-BR-008 | Unpublish removes content from public view. |
| CMS-BR-009 | Unpublished content may be republished. |
| CMS-BR-010 | Preserve content change and publication history. |
| CMS-BR-011 | Content may be automatically published at a scheduled time. |
| CMS-BR-012 | Scheduled content is not published before its scheduled time. |
| CMS-BR-013 | Expiry time must be after publication time. |
| CMS-BR-014 | Expired content automatically becomes invisible publicly. |
| CMS-BR-015 | Scheduled publication may be cancelled or rescheduled. |
| CMS-BR-016 | Repeating a scheduled event must not duplicate publication. |
| CMS-BR-017 | Page slug must be unique within an institution. |
| CMS-BR-018 | Generate slug from title; permit edits. |
| CMS-BR-019 | Do not delete the core functionality of approved system pages. |
| CMS-BR-020 | Support menus and submenus. |
| CMS-BR-021 | No self-parent or indirect parent cycles. |
| CMS-BR-022 | Menu and homepage section display order is editable. |
| CMS-BR-023 | Links to unpublished/deleted pages must not remain active. |
| CMS-BR-024 | Optional homepage sections can be toggled. |
| CMS-BR-025 | Protect header, footer and mandatory system functions. |
| CMS-BR-026 | Retain existing Homepage and Dashboard master design. |
| CMS-BR-027 | Banner requires an image. |
| CMS-BR-028 | Banner button requires a valid destination when used. |
| CMS-BR-029 | Notice requires description or attachment at publication. |
| CMS-BR-030 | Notice and download categories are managed separately. |
| CMS-BR-031 | Photo albums support multiple images. |
| CMS-BR-032 | Gallery captions and display order are editable. |
| CMS-BR-033 | Video gallery uses only approved safe URLs. |
| CMS-BR-034 | Hiding a published album hides its gallery images. |
| CMS-BR-035 | Validate file type, size and actual content before upload acceptance. |
| CMS-BR-036 | Reject malicious scripts and executable files. |
| CMS-BR-037 | Optimize website images as appropriate. |
| CMS-BR-038 | Reuse a media file across multiple content items. |
| CMS-BR-039 | Do not directly delete a referenced media file. |
| CMS-BR-040 | Show usage references before file deletion. |
| CMS-BR-041 | Unpublished/private files require authorization to download. |
| CMS-BR-042 | Separate access control for admission documents, personal documents and public media. |
| CMS-BR-043 | Staff master data comes from M07/M08. |
| CMS-BR-044 | Do not duplicate staff profiles in CMS. |
| CMS-BR-045 | One public teacher profile even across multiple media/versions. |
| CMS-BR-046 | Teacher media and subjects derive from actual teaching assignments. |
| CMS-BR-047 | Control staff public visibility independently. |
| CMS-BR-048 | Do not expose private phone, salary, NID or confidential documents. |
| CMS-BR-049 | Automatically hide inactive staff profiles. |
| CMS-BR-050 | Publish only authorized committee, messages, achievements and facilities information. |
| CMS-BR-051 | Do not publish parent testimonial without consent. |
| CMS-BR-052 | FAQ and event highlights are separately manageable and publishable. |
| CMS-BR-053 | M05 controls CMS permissions centrally. |
| CMS-BR-054 | View, Create, Edit, Delete and Publish permissions are separate. |
| CMS-BR-055 | Hide unauthorized action buttons. |
| CMS-BR-056 | Check authorization for every action on the backend. |
| CMS-BR-057 | Changing URL/ID must not permit unauthorized content access. |
| CMS-BR-058 | Record important create/edit/delete/publish actions in audit log. |
| CMS-BR-059 | Editors cannot change their own permissions. |
| CMS-BR-060 | Disabling an account terminates its CMS access. |
| CMS-BR-061 | Support Bangla and English content. |
| CMS-BR-062 | Fallback to authorized available language when translation absent. |
| CMS-BR-063 | Website language and academic medium/version remain separate. |
| CMS-BR-064 | SEO title and description are editable. |
| CMS-BR-065 | Sanitize or reject malicious rich-text HTML/scripts. |
| CMS-BR-066 | Check dependencies before deleting referenced content. |
| CMS-BR-067 | Prevent unintended overwrite from concurrent editors. |
| CMS-BR-068 | Use transactions for important database changes. |
| CMS-BR-069 | Update relevant public cache after publish/update/unpublish. |
| CMS-BR-070 | All data access is restricted to the institution's school scope. |

### 6.1 Publication and permission examples

Create → Save Draft → Preview → authorized validation → Publish. Editing V1 creates V2 draft; public continues to display V1 until successful V2 publication. Unpublish/expiry removes public visibility. Scheduling targets a specific version. Permission sample (not fixed roles): Admin may view/create/edit/preview/publish/schedule/unpublish/delete; Publisher same except delete; Editor view/create/edit/preview only; Viewer view only. M05 determines actual role/action/school scopes. No mandatory two-person approval was specified; a separate reviewer policy remains a configuration/permission design question. Do not infer a right to publish from edit permission.

## 7. Module integration

| Integration ID | Module | Contract |
| --- | --- | --- |
| CMS-INT-001 | M01 Public Website | Provide authorized published content and protected media |
| CMS-INT-002 | M03 Admin Dashboard | Recent activity, pending publication, permission-aware quick links |
| CMS-INT-003 | M04 Institution Configuration | Institution name/logo/language/date and time format |
| CMS-INT-004 | M05 User & Permission | Identity and create/edit/delete/publish authorization |
| CMS-INT-005 | M07 Teacher Management | Staff profile and teaching assignments |
| CMS-INT-006 | M08 Employee Management | Employee identity and designation |
| CMS-INT-007 | M12 Class & Subject | Academic filter reference data; medium from M04 |

| Event | Automatic effect |
| --- | --- |
| Notice Published | Homepage and notice board update |
| Banner Published | Homepage slider update |
| Page Published | Public page update |
| Menu Updated | Navigation update after authorized publication |
| Gallery Published | Public gallery update |
| Homepage Section Changed | Homepage layout update after authorized publication |
| Teacher Profile Published | Teacher directory update |
| Teacher Assignment Changed | Authorized public medium/subject projection update |
| Staff Deactivated | Hide public profile |
| Institution Information Updated | Header/footer/contact update |
| FAQ Published | Homepage FAQ update |
| Content Expired | Public access closes |
| Content Unpublished | Remove public visibility |
| User Permission Revoked | CMS action access stops |

| Rule ID | Integration rule |
| --- | --- |
| CMS-IR-001 | Do not enter the same information twice across modules. |
| CMS-IR-002 | Each data element has a designated source module. |
| CMS-IR-003 | CMS does not modify student/teacher/employee master data. |
| CMS-IR-004 | Check all CMS permissions via M05. |
| CMS-IR-005 | M01 consumes only authorized published content. |
| CMS-IR-006 | Check file references across relevant content. |
| CMS-IR-007 | Update public cache after successful database transaction. |
| CMS-IR-008 | Repeated publication events do not create duplicates. |
| CMS-IR-009 | Log integration errors. |
| CMS-IR-010 | Recheck authorization and validation at scheduled execution. |
| CMS-IR-011 | Preserve previous published versions and revision history. |
| CMS-IR-012 | All integrations stay within the same school scope. |

Architecture: Django modular monolith, service layer, ORM and PostgreSQL shared database. Django templates, HTMX and JavaScript frontend per master plan. No separate CMS database or microservice required. Trigger changes after successful transactions; retain failure diagnostics. Scheduled-task technology is not selected yet.

## 8. Database mapping and approved schema proposals

17 existing mapped tables (including shared media_files), 7 approved proposed additions = 24 mapped CMS tables; external staff/configuration/user/audit source tables are not counted as new CMS tables. The number is not the entire project schema count. Reuse `critical_events` for append-only audit records, with redacted change summaries, not a standalone new audit module.

| Table | Purpose | State |
| --- | --- | --- |
| cms_pages | Content pages and SEO | Existing draft |
| cms_banners | Banner and slider | Existing draft |
| cms_notices | Notices | Existing draft |
| notice_attachments | Notice attachments | Existing draft |
| cms_categories | Notice/download categories | Existing draft |
| cms_albums | Photo albums | Existing draft |
| cms_gallery_items | Gallery images | Existing draft |
| cms_videos | Video records | Existing draft |
| cms_menus | Menu tree | Existing draft |
| cms_messages | Principal/Chairman messages | Existing draft |
| cms_committee_members | Committee introductions | Existing draft |
| cms_downloads | Download records | Existing draft |
| cms_achievements | Achievements | Existing draft |
| cms_facilities | Facilities | Existing draft |
| cms_home_sections | Homepage section control | Existing draft |
| media_files | Shared media metadata/storage reference | Existing draft |
| staff_public_profiles | Staff publication visibility | Existing draft |
| cms_testimonials | Consented parent statements | Approved proposal; DDL pending |
| cms_faqs | FAQ content | Approved proposal; DDL pending |
| cms_events | Event highlights | Approved proposal; DDL pending |
| cms_content_items | Central content identity and current publication state | Approved proposal; DDL pending |
| cms_content_versions | Immutable revision snapshots | Approved proposal; DDL pending |
| cms_publication_schedules | Version-specific scheduling and expiry | Approved proposal; DDL pending |
| cms_version_media_refs | Media references by content version | Approved proposal; DDL pending |

### 8.1 Proposed table structures

All new tables have appropriate primary keys, school scope and audit timestamps as applicable. Fields below preserve the approved design; exact nullability, foreign-key enforcement, unique constraints and migration ordering will be finalized in STEP 00.06. FK references must remain within the institution.

#### `cms_testimonials`

| Column | Type / reference | Requirement/default |
| --- | --- | --- |
| content_item_id | UUID FK → cms_content_items | R |
| name | VARCHAR(200) | R |
| public_identity | VARCHAR(150) | O |
| photo_id | UUID FK → media_files | O |
| testimonial | TEXT | R |
| consent_given | BOOLEAN | false |
| consent_recorded_at | TIMESTAMPTZ | C |
| sort_order | INTEGER | 0 |

#### `cms_faqs`

| Column | Type / reference | Requirement/default |
| --- | --- | --- |
| content_item_id | UUID FK → cms_content_items | R |
| question | VARCHAR(500) | R |
| answer | JSONB | R |
| sort_order | INTEGER | 0 |

#### `cms_events`

| Column | Type / reference | Requirement/default |
| --- | --- | --- |
| content_item_id | UUID FK → cms_content_items | R |
| title | VARCHAR(200) | R |
| description | JSONB | R |
| event_date | DATE | C |
| cover_image_id | UUID FK → media_files | O |
| sort_order | INTEGER | 0 |

#### `cms_content_items`

| Column | Type / reference | Requirement/default |
| --- | --- | --- |
| id | UUID PK | R |
| school_id | UUID FK → schools | R |
| content_type | VARCHAR(40) | R |
| draft_version_id | UUID FK → cms_content_versions | O |
| published_version_id | UUID FK → cms_content_versions | O |
| publication_status | VARCHAR(20) | draft |
| created_by | UUID FK → users | R |
| created_at | TIMESTAMPTZ | A |
| updated_at | TIMESTAMPTZ | A |

#### `cms_content_versions`

| Column | Type / reference | Requirement/default |
| --- | --- | --- |
| content_item_id | UUID FK → cms_content_items | R |
| version_number | INTEGER | A |
| content_snapshot | JSONB | R |
| created_by | UUID FK → users | R |
| created_at | TIMESTAMPTZ | A |
| change_summary | TEXT | O |

#### `cms_publication_schedules`

| Column | Type / reference | Requirement/default |
| --- | --- | --- |
| content_item_id | UUID FK → cms_content_items | R |
| version_id | UUID FK → cms_content_versions | R |
| scheduled_at | TIMESTAMPTZ | R |
| expires_at | TIMESTAMPTZ | O |
| scheduled_by | UUID FK → users | R |
| execution_status | VARCHAR(20) | pending |
| executed_at | TIMESTAMPTZ | A |
| failure_reason | TEXT | C |

#### `cms_version_media_refs`

| Column | Type / reference | Requirement/default |
| --- | --- | --- |
| version_id | UUID FK → cms_content_versions | R |
| media_file_id | UUID FK → media_files | R |
| reference_role | VARCHAR(50) | R |

### 8.2 Relationship and version mapping

- Typed CMS records link to central content items; content item has many versions and schedules; a version has many media references; media file has many references. Current draft/published pointers must belong to the same content item and school. Public reads use the published snapshot, not mutable draft data. Example: NOTICE-001, V1 January 1, V2 January 5; only switching the published pointer via validated transaction makes V2 current. Historical V1 remains stored.
- Snapshot covers localized fields and child data (including notice attachments and album images). Complete menu/homepage layout is validated and published as a unit. Avoid two independent authoritative publication states in old typed tables and central items. Exact aggregate representation awaits 00.06.
- Reuse files by storage reference, not duplicate uploads. `media_files` stores storage_key, original_name, mime_type, file_size, sha256, access_level (private default). Check current, draft, historical version and external-module references before deleting. Usage links do not themselves authorize public file access.
- Teacher/employee profiles use staff reference and explicit public fields; do not copy private master data. Teacher assignment medium/subject projection respects current effective academic records and deduplicates staff.

### 8.3 Approved database rules

| Rule ID | Database rule |
| --- | --- |
| CMS-DBR-001 | Every table has a primary key. |
| CMS-DBR-002 | Use foreign-key relationships for related records. |
| CMS-DBR-003 | Each content item has a stable identity. |
| CMS-DBR-004 | Published content versions are immutable. |
| CMS-DBR-005 | Each item has at most one current published version. |
| CMS-DBR-006 | Change publication pointer and status in one transaction. |
| CMS-DBR-007 | No duplicate page slug within a school. |
| CMS-DBR-008 | Do not delete referenced media. |
| CMS-DBR-009 | Media is private by default. |
| CMS-DBR-010 | Repeated schedule execution must not duplicate publication. |
| CMS-DBR-011 | Check version conflicts during concurrent editing. |
| CMS-DBR-012 | Do not duplicate teacher/employee master data. |
| CMS-DBR-013 | Enforce school scope across relationships. |
| CMS-DBR-014 | Index relevant search, status, slug and schedule fields. |
| CMS-DBR-015 | Log important actions using existing audit table. |
| CMS-DBR-016 | Validate and publish complete menu/homepage layout changes together. |

### 8.4 Baseline modifications and outstanding design checks

Approved design requires central content identity, a single authoritative publication state, attachment version history, bilingual editorial fields, expiry handling, context-aware alt text, protected system pages/reserved URLs, immutable version history and testimonial consent. These require revisions to the baseline schema. No DDL has been applied.

Implementation checks (not additional owner-approved features): reconcile typed rows with JSON snapshots; same-item/school pointer and schedule constraints; unique version numbers and typed identity; published state versus pending draft/scheduled revision and non-overlapping overview counts; immediate publication expiry storage (not only scheduled items); scheduled retries and outdated task cancellation; permission and validation at execution; route/slug uniqueness when drafts change; media revocation, usage detection and cache safety; consent evidence/withdrawal policy; retention for historical versions; transaction and index strategy. The baseline permits a parent-only menu with no URL target; preserve that exception. Full column-level mapping of all 96 IDs, constraints, ERD and final table count belong to STEP 00.06. No new unapproved tables beyond the seven proposals in this document.

## 9. UI/UX specification

Use the actual existing dashboard.html and index.html as master design references. Preserve existing rounded outer shell, blue gradient Sidebar and Topbar, identity/logo, decorative waves, search bar, notification/user area, rounded white cards, typography hierarchy and responsive navigation. Replace old red branding with Emerald Green; retain red for errors/destructive warnings only. Keep original logo. The exact approved global palette is Blue #103E80, Emerald #059669, Gold #FFD21A, Background #F5F7FB, White #FFFFFF, Text #172B4D. Existing reference navy/blue gradients and darker emerald #047857 for suitable contrast are wireframe implementation variants, not a separate theme. Existing source uses Segoe UI/Arial; M01 proposed Inter/Hind Siliguri; final font choice/contrast/accessibility checks deferred, preserve master visual style. GitHub currently retains original red branding and has not been edited.

Page-specific wireframes are documented as ordered layouts in section 3 (all 24 pages); common shell as above. Mobile: collapsible sidebar, single-column forms, scrollable tables, compact search, touch-friendly controls. Tablet: adapt card grids and forms. Show permission-aware actions; use accessible keyboard reorder alternatives, clear validation and empty/loading states. Public preview follows existing homepage. The approved interactive wireframes were layout prototypes with placeholder logos/data; no live upload/save/publish or pixel-perfect rendering was verified. This Markdown retains textual wireframe specs, not separate rendered images or executable prototypes.

### 9.1 Reusable components

| Component ID | Component | Usage |
| --- | --- | --- |
| CMS-UI-001 | Master Sidebar | All admin pages |
| CMS-UI-002 | Master Topbar | All admin pages |
| CMS-UI-003 | Statistics Card | Overview |
| CMS-UI-004 | Data Table | Content lists |
| CMS-UI-005 | Search & Filter | Content and staff lists |
| CMS-UI-006 | Rich Text Editor | Page, notice, FAQ |
| CMS-UI-007 | Media Picker | Image/file selection |
| CMS-UI-008 | Gallery Card | Banner, album, media |
| CMS-UI-009 | Language Tab | Bangla/English content |
| CMS-UI-010 | Publication Controls | Draft, publish, schedule |
| CMS-UI-011 | Version History | Content revisions |
| CMS-UI-012 | Preview Panel | Public website preview |
| CMS-UI-013 | Reorder Component | Menu, banner, sections |
| CMS-UI-014 | Confirmation Dialog | Delete, publish, unpublish |
| CMS-UI-015 | Pagination | Long lists |
| CMS-UI-016 | Validation & Feedback | Forms |
| CMS-UI-017 | Permission-aware Actions | All CMS pages |
| CMS-UI-018 | Empty & Loading State | All CMS pages |

## 10. Proposed acceptance tests (not executed)

| Test ID | Scenario | Expected result |
| --- | --- | --- |
| M02-T01 | Create draft notice | Not publicly visible |
| M02-T02 | Publish valid notice with permission | Visible in notice board and homepage where applicable |
| M02-T03 | Edit published V1 | Public retains V1 until new V2 authorized |
| M02-T04 | Publish V2 | Current version switches atomically; V1 retained |
| M02-T05 | Unpublish or expire | Public visibility removed, including protected file routes |
| M02-T06 | Republish eligible content | Authorized content visible again |
| M02-T07 | Schedule future version | Not public before due time; publish after valid execution |
| M02-T08 | Cancel/reschedule task | Obsolete task cannot publish |
| M02-T09 | Retry scheduled event | No duplicate publication |
| M02-T10 | Revoke publisher permission before execution | Publication blocked, failure recorded |
| M02-T11 | Set expiry before publication | Validation rejects |
| M02-T12 | Duplicate same-school slug | Rejected |
| M02-T13 | Different-school data access by URL | Denied |
| M02-T14 | Delete protected system page | Blocked |
| M02-T15 | Menu parent cycle | Rejected |
| M02-T16 | Menu to unpublished page | Not active |
| M02-T17 | Homepage section reorder/toggle | Authorized layout changes atomically; core functions protected |
| M02-T18 | Notice without body or attachment | Publication blocked |
| M02-T19 | Invalid banner button URL | Rejected |
| M02-T20 | Malicious rich text or executable file | Rejected or sanitized safely; no execution |
| M02-T21 | Referenced media delete | Blocked, usage displayed |
| M02-T22 | Private file direct access | Denied |
| M02-T23 | Reuse media across content | Same file reference; no required duplicate upload |
| M02-T24 | Teacher with three media assignments | One published profile; correct medium/subject filters |
| M02-T25 | Staff deactivated | Profile hidden |
| M02-T26 | Testimonial without consent | Publish blocked |
| M02-T27 | Editor attempts publish | Denied both UI and server |
| M02-T28 | Concurrent edit stale version | Conflict detected, no silent overwrite |
| M02-T29 | Bangla/English switch and missing translation | Correct independent language/fallback |
| M02-T30 | CMS audit/history and dashboard | Authorized actor/action/time recorded; no secret leakage |
| M02-T31 | Publish transaction fails | No inconsistent public state or premature cache change |
| M02-T32 | Mobile/desktop, keyboard reorder, empty states | Usable layout and clear feedback |
| M02-T33 | Gallery album unpublish | Images no longer publicly visible through album |
| M02-T34 | Category/reference archive | No dangling invalid references |

All acceptance cases are proposed from the approved rules; no code, test fixtures, migrations or runtime tests have been run. Exact security/performance thresholds and formal test fixture data are deferred.

## 11. Approval register and carry-forward decisions

| Sequence | Decision | State |
| --- | --- | --- |
| M01 | Final Specification V1.0 | Accepted by owner |
| M02-01 | 25 functions; existing Homepage/Dashboard design constraint | Approved |
| M02-02 | 24 page templates and grouped sidebar | Approved |
| M02-03 | 24 page structures | Approved |
| M02-04 | 96 field IDs and input rules | Approved |
| M02-05 | Outputs for 24 pages and eight monitoring lists | Approved |
| M02-06 | 70 business rules | Approved |
| M02-07 | 7 module integration contracts and 12 integration rules | Approved |
| M02-08 | 17 existing mapped tables, seven new proposals, 16 database rules | Approved for design; DDL deferred |
| M02-09 | 24 UI/UX wireframes, 18 reusable components | Approved |
| M02-10 | This consolidated documentation | Created; owner acceptance pending |

Open items: deployment model; full DB schema/ERD/column mapping (00.06); final role/action matrix and fixtures (00.07); scheduling implementation, exact media limits and storage, cache invalidation and concurrency mechanism, stack version/dependency approval (technical design/Phase 01); final UI rendering/accessibility and application of authorized green branding during implementation. Decisions in section 8.4 are implementation checks, not an expansion of the approved scope. M01 documentation remains accepted; update its cross-module references in the consolidated design review rather than silently changing its accepted file.

Next: owner accepts this M02 document; then M03 Admin Dashboard Function List. M04 Institution Configuration and M05 User & Permission follow within STEP 00.02. Actual website/CMS implementation remains Phase 06, subject to prerequisites and approval. No source edits, installations, migrations, commits, pushes or deployment authorized by this document alone.
