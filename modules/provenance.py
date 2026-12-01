
import hashlib
import json
from pathlib import Path


def calculate_sha256(file_path):
    """
    Calculate the SHA-256 fingerprint of an actual file.

    Reads the file in binary mode so the hash represents
    its actual contents, not its filename or version.
    """
    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(
            f"Artefact not found: {file_path}"
        )

    sha256 = hashlib.sha256()

    with file_path.open("rb") as artefact:
        for chunk in iter(lambda: artefact.read(65536), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def load_provenance_registry(registry_path):
    """
    Load the model provenance registry from JSON.
    """
    registry_path = Path(registry_path)

    if not registry_path.is_file():
        raise FileNotFoundError(
            f"Registry not found: {registry_path}"
        )

    with registry_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def verify_model_provenance(record, project_root="."):
    """
    Compare approved and deployed model artefacts.

    Detects:
    - Missing artefacts
    - SHA-256 integrity mismatches
    - Model version mismatches
    - Pending or rejected approval
    """

    root = Path(project_root)

    exceptions = []

    approved_path = root / record["approved_artifact"]
    deployed_path = root / record["deployed_artifact"]

    result = {
        "model_id": record.get("model_id"),
        "model_name": record.get("model_name"),
        "approved_version": record.get("approved_version"),
        "deployed_version": record.get("deployed_version"),
        "approved_sha256": None,
        "deployed_sha256": None,
        "integrity_status": "NOT VERIFIED",
        "approval_status": record.get(
            "approval_status", "UNKNOWN"
        ),
        "provenance_status": "NOT VERIFIED",
        "recommendation": "HOLD",
        "exceptions": exceptions
    }

    try:
        approved_hash = calculate_sha256(approved_path)
        deployed_hash = calculate_sha256(deployed_path)

        result["approved_sha256"] = approved_hash
        result["deployed_sha256"] = deployed_hash

    except FileNotFoundError as error:
        exceptions.append(str(error))
        result["integrity_status"] = "FAILED"
        result["provenance_status"] = "EXCEPTION"
        result["recommendation"] = "HOLD"
        return result

    if approved_hash == deployed_hash:
        result["integrity_status"] = "PASS"
    else:
        result["integrity_status"] = "FAILED"
        exceptions.append(
            "Approved and deployed artefact fingerprints differ."
        )

    if record.get("approved_version") != record.get(
        "deployed_version"
    ):
        exceptions.append("Approved and deployed versions differ.")

    approval = str(
        record.get("approval_status", "UNKNOWN")
    ).upper()

    if approval != "APPROVED":
        exceptions.append(
            f"Model approval is not valid: {approval}."
        )

    if exceptions:
        result["provenance_status"] = "EXCEPTION"
        result["recommendation"] = "HOLD"
    else:
        result["provenance_status"] = "VERIFIED"
        result["recommendation"] = "ALLOW"

    return result


def verify_entire_registry(registry_path, project_root="."):
    """
    Verify every model record in the provenance registry.
    """
    registry = load_provenance_registry(registry_path)

    records = registry if isinstance(registry, list) else registry.get(
        "models", []
    )

    return [
        verify_model_provenance(record, project_root)
        for record in records
    ]
