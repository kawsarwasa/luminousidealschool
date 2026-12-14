"""Load a deployment-pinned, independently reviewed list. No fallback to proposals."""
import hashlib
import json
from functools import lru_cache
from pathlib import Path

from django.conf import settings
from django.core.exceptions import PermissionDenied

from .registry_review import _read, _keyed, review_registry


def source_digest(directory):
    digest = hashlib.sha256()
    for name in ("02_Master_Action_Registry.csv", "04_Grantable_Permission_Registry.csv",
                 "05_Non_Grantable_Access_Paths.csv", "07_Approval_Authority_Matrix.csv",
                 "11_Master_Authorization_and_Role_Policy.md"):
        digest.update(hashlib.sha256((directory / name).read_bytes()).digest())
    return digest.hexdigest()


@lru_cache(maxsize=4)
def load_decisions(path, fingerprint, school_id):
    raw = Path(path).read_bytes()
    if not fingerprint or hashlib.sha256(raw).hexdigest() != fingerprint:
        raise ValueError("Unpinned review")
    report = json.loads(raw)
    directory = settings.BASE_DIR / "docs/master/permissions/STEP_00.07_R1"
    review_registry(directory)
    if (report["school_id"] != str(school_id) or report["source_digest"] != source_digest(directory)
            or not all(isinstance(report[k], str) and report[k].strip()
                       for k in ("reviewer", "review_revision", "authority_decision"))
            or report["approved"] is not True):
        raise ValueError("Missing review evidence")
    rows = _keyed(_read(directory, "04_Grantable_Permission_Registry.csv"))
    if report["decisions"].keys() != rows.keys():
        raise ValueError("Incomplete review")
    approved = {}
    for key, row in rows.items():
        entry = report["decisions"][key]
        if entry is None:
            continue  # Explicit exclusion, never a grant.
        if (entry["scope"] != row["scope_kind"] or type(entry["privileged_mfa"]) is not bool
                or (row["requires_privileged_mfa"] == "YES_PROPOSED" and not entry["privileged_mfa"])):
            raise ValueError("Scope or MFA mismatch")
        approved[key] = (entry["scope"], entry["privileged_mfa"])
    return approved


def reviewed_actions(policy):
    path, fingerprint = settings.PERMISSION_REVIEW_FILE, settings.PERMISSION_REVIEW_SHA256
    if (not path or not fingerprint or not isinstance(policy.mfa_policy, dict)
            or policy.mfa_policy.get("review_sha256") != fingerprint):
        raise PermissionDenied
    try:
        return load_decisions(path, fingerprint, policy.school_id)
    except (OSError, TypeError, ValueError, KeyError, AttributeError):
        raise PermissionDenied from None
