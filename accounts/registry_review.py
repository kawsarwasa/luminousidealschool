"""Read and reconcile the approved source inventories before independent semantic review."""
import csv
from collections import Counter
from pathlib import Path

from .access_models import Permission


def _read(directory, name):
    with (Path(directory) / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _keyed(rows):
    result = {}
    for row in rows:
        key = row["action_key"]
        if key != f"{row['module_code']}:{row['action_code']}" or key in result:
            raise ValueError(f"Invalid or duplicate action key: {key}")
        result[key] = row
    return result


def review_registry(directory):
    master = _keyed(_read(directory, "02_Master_Action_Registry.csv"))
    grants = _keyed(_read(directory, "04_Grantable_Permission_Registry.csv"))
    other = _keyed(_read(directory, "05_Non_Grantable_Access_Paths.csv"))
    if grants.keys() & other.keys() or (grants | other) != master:
        raise ValueError("The two source lists must partition the full master action registry exactly.")
    flags = Counter()
    for key, row in grants.items():
        if row["access_kind"] != "ROLE_GRANT" or row["scope_kind"] not in Permission.Scope.values:
            raise ValueError(f"Invalid grant scope: {key}")
        if len(row["module_code"]) > 12 or len(row["action_code"]) > 60:
            raise ValueError(f"Permission key exceeds the accepted database width: {key}")
        flag = row["requires_privileged_mfa"]
        if flag not in {"M05_BASELINE_OR_INSTITUTION_POLICY", "YES_PROPOSED"}:
            raise ValueError(f"Unknown MFA classification: {key}")
        flags[flag] += 1
    if any(row["access_kind"] == "ROLE_GRANT" or row["scope_kind"] != "not_grantable" for row in other.values()):
        raise ValueError("A non-grantable access path has grant semantics.")
    workflows = _read(directory, "07_Approval_Authority_Matrix.csv")
    for workflow in workflows:
        for key in workflow["ordered_action_keys"].split(";"):
            if key.strip() not in master:
                raise ValueError(f"Unknown workflow action in {workflow['workflow']}: {key.strip()}")
    return {"master_actions": len(master), "role_grants": len(grants), "non_grantable": len(other),
            "approval_workflows": len(workflows), "mfa_source_classifications": dict(sorted(flags.items()))}
