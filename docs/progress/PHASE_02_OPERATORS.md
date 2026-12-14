# School office setup and verification

This development checkpoint implements part of M04 and M05. The first account flow requires private school inputs. There is no shared password, fixture account in migrations, public registration or automatically privileged role. The school determines the accounts, titles and grants. Production release and institutional acceptance remain pending.

## Verify without institutional data

Run the following in a development environment configured as in the repository README. The test database must be isolated from school data. The test mail backend is in memory.

```sh
python manage.py check_permission_registry
python manage.py migrate --noinput
python manage.py makemigrations --check --dry-run
python manage.py test tests
```

The registry command prints a source digest and counts. It does not approve any proposed permission. Django's auth.W004 warning reflects per-school case-insensitive username uniqueness. The generic backend refuses authentication. The operator flow resolves a trusted school before looking up users.

## Deployment inputs for an authorized operator

1. Keep private files and credentials outside Git and the public static/media directories. Provide the deployment UUID in LUMINOUS_SCHOOL_ID. The new-school command only inserts a school. It refuses an existing school. A legacy deployment needs separate reconciliation.
2. Retain the original independent G06-02 evidence. Translate the recorded decisions into the private JSON structure below. Validate the source digest from the deployed checkout against the reviewed inputs. The deployment authority must independently pin the exact file bytes using LUMINOUS_PERMISSION_REVIEW_SHA256 and set LUMINOUS_PERMISSION_REVIEW_FILE to the absolute file path. A digest binds contents. It cannot prove reviewer identity. Never treat an unsigned draft as an approval.
3. Use LUMINOUS_MFA_KEYS as documented in README. Set LUMINOUS_SMTP_HOST, LUMINOUS_SMTP_USER, LUMINOUS_SMTP_PASSWORD and LUMINOUS_FROM_EMAIL through the private runtime environment. The SMTP transport uses STARTTLS on port 587. Keep debug off and use HTTPS for any real account.
4. Validate the deployment plan against the approved initial account list and channel evidence. Pin its exact bytes via LUMINOUS_BOOTSTRAP_SHA256. Do not include passwords, TOTP keys or raw identity evidence in the plan. Keep the original evidence private and use its reference.
5. Run the preflight below. It attempts inserts within a rolled-back transaction. No school rows or invitations survive preflight. Apply only for a separately authorized initial installation. A successful commit precedes email delivery. If delivery fails, inspect the committed accounts before retrying. The recovery command for a pending invitation uses its existing verified destination after a 15-minute cooldown.

```sh
python manage.py bootstrap_school /private/initial-plan.json
python manage.py bootstrap_school /private/initial-plan.json --apply
python manage.py send_account_code USERNAME
```

### Review JSON contract

| Key | Content |
|---|---|
| school_id | Deployment UUID as canonical text |
| source_digest | Digest over the five reviewed source files, printed by check_permission_registry |
| reviewer, review_revision, authority_decision | Recorded reviewer, reviewed revision and authority decision or evidence reference |
| approved | Boolean true for the approved review |
| decisions | Object with each of the 733 grantable action keys exactly once. Each value is null for an explicit exclusion or an object containing scope and privileged_mfa. Scope must match the reviewed source and privileged_mfa must be a boolean. Proposed mandatory MFA cannot be weakened by this importer. |

A scope correction or a change to the mandatory classification requires a reconciled source revision. The office always requires an enrolled second factor. The importer never gives a teaching, personal, anonymous or internal access path school-wide scope. It does not execute delegation or self-approval policies.

### Initial plan JSON contract

| Key | Content |
|---|---|
| school_id, review_sha256 | Same deployment UUID and exact pinned review digest |
| approval_reference | Evidence of the authorized initial deployment plan |
| identity | School identity fields from the README preflight, including name_bn and address. Preserve EIIN as text. |
| operators | Array of approved entries. Each has username, role, email, verification_reference and actions. Use distinct verified addresses and distinct initial role names. The actions array contains only the specifically approved school-level M02–M13 keys for that role. |

Each initial role gets only those actions, with no delegation. Provide distinct responsible operators for authoring and independent review. The history page requires read_configuration_history. An authorized reviewer needs the corresponding source read, review_configuration and approve_configuration. Applying requires apply_configuration. Review alone cannot apply. Use the registry for exact action keys and each additional operation. Never grant all actions to make a missing page appear.

## Operator use

- Open `/account/claim/` and select activation. Enter the emailed one-time code and a new password. An invitation expires after 24 hours.
- Open `/login/`. On first enrollment, add the private key to an authenticator and verify the current six-digit code. Other users cannot see the key. Later sign-ins use the enrolled authenticator. Recovery of a lost authenticator requires an independent identity-verified process and is not exposed by this checkpoint.
- Open `/office/`. The menu is built from current grants. A current M03 dashboard_overview grant opens the live dashboard. Each panel separately checks its required grants. Other authorized operators land at the school office. Idle timeout is 30 minutes and maximum lifetime is 12 hours. For a critical action after five minutes, log out and authenticate again. Use POST logout.
- A verified password reset begins at `/account/forgot/`. Run `python manage.py deliver_reset_mail` from the deployment's private worker regularly, within the 30-minute reset window. Without a worker no reset email leaves the queue. Each run claims up to 50 attempts with two-minute leases. Inspect failed event deliveries and transport health without exposing message bodies. Successful reset revokes previous sessions and preserves MFA.
- For school identity, enabled mediums or draft-year activation, create a draft, submit it through change history, have a different authorized reviewer check it, then apply it. Reopen a returned identity or medium proposal to revise it. A stale proposal requires rechecking the latest version.
- Optional deployment settings SCHOOL_IDENTITY_REQUIREMENTS take the identity form's requires_english, requires_eiin and requires_board flags. SCHOOL_HOLIDAY_TYPES maps approved codes to labels. SCHOOL_DOCUMENT_SIZES maps approved document codes to lists of approved paper sizes. The latter two selectors remain unavailable until supplied. The template preview is a draft and cannot issue an official document.

## Remaining dependencies

The independent review file, verified institutional mail and bootstrap authority have not been installed by this change. Role assignment changes, delegation, complete last-administrator logic, staff/student identity linkage, exact academic scope enforcement, administrative MFA recovery and full exports remain outstanding. School logo/seal media, published calendar impacts, signatories, official template workflows and later academic dependencies remain outstanding. The calendar editor only writes to draft years. Existing operational mediums cannot be disabled through this checkpoint. Changing localization stores the selected formats. Consumption across future pages remains open. General configuration outbox consumers beyond reset delivery are pending. No production data, student records or real credentials are supplied.
