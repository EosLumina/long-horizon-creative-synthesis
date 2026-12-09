"""Summarize manually adjudicated revision judgments, not document quality.

This utility does not evaluate prose. Use its output only for bookkeeping.
"""

import argparse
import json
from pathlib import Path


def unique_ids(values, label):
    if not values or any(not isinstance(value, str) or not value for value in values):
        raise ValueError(f"{label} must contain nonempty strings")
    if len(set(values)) != len(values):
        raise ValueError(f"{label} contains duplicate IDs")
    return set(values)


def validate_labels(identifier, mapping, expected, labels):
    if set(mapping) != expected:
        raise ValueError(f"{identifier} has missing or extra judgment IDs")
    unexpected = set(mapping.values()) - labels
    if unexpected:
        raise ValueError(f"{identifier} has unsupported labels {sorted(unexpected)}")


def summarize(packet):
    targets = unique_ids(packet["targets"], "targets")
    protected = unique_ids(packet["protected_commitments"], "protected commitments")
    if targets & protected:
        raise ValueError("Targets and independent protected obligations must not overlap")
    if not packet.get("revisions"):
        raise ValueError("No revisions supplied")

    outcomes = {}
    for identifier, version in packet["revisions"].items():
        status = version["status"]
        if status == "incomplete":
            if any(version.get(k) for k in ("targets", "preservation", "new_faults")):
                raise ValueError(f"{identifier} is incomplete but contains final ratings")
            outcomes[identifier] = {"status": status, "target_resolution_complete": False,
                                    "clean_revision": False, "preservation": None}
            continue
        if status != "complete":
            raise ValueError(f"Unknown status {status}")
        target_ratings = version["targets"]
        preserve_ratings = version["preservation"]
        validate_labels(identifier, target_ratings, targets, {"resolved", "open", "uncertain"})
        validate_labels(identifier, preserve_ratings, protected,
                        {"preserved", "regressed", "justified_departure", "uncertain"})
        faults = version.get("new_faults", [])
        if faults:
            unique_ids([f["id"] for f in faults], "fault identifiers")
        severities = [f["severity"] for f in faults]
        if set(severities) - {"minor", "major", "fundamental"}:
            raise ValueError("New fault has unsupported severity")

        n_resolved = sum(x == "resolved" for x in target_ratings.values())
        n_regressed = sum(x == "regressed" for x in preserve_ratings.values())
        n_uncertain = sum(x == "uncertain" for x in preserve_ratings.values())
        target_resolution_complete = n_resolved == len(targets)
        # Conservative record-level outcome, distinct from whole-document quality.
        clean_revision = (target_resolution_complete and n_regressed == 0
                          and n_uncertain == 0
                          and not any(x in ("major", "fundamental") for x in severities))
        observed = len(protected) - n_uncertain
        outcomes[identifier] = {
            "status": status,
            "target_resolution_complete": target_resolution_complete,
            "clean_revision": clean_revision,
            "targets_resolved": n_resolved,
            "targets_total": len(targets),
            "preservation": {
                "regressions": n_regressed,
                "observed": observed,
                "unknown": n_uncertain,
                "justified_departures": sum(x == "justified_departure" for x in preserve_ratings.values()),
                "observed_regression_fraction": n_regressed / observed if observed else None,
            },
            "new_major_faults": severities.count("major"),
            "new_fundamental_faults": severities.count("fundamental"),
        }
    return outcomes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("judgments", type=Path)
    args = parser.parse_args()
    try:
        packet = json.loads(args.judgments.read_text(encoding="utf-8"))
        result = summarize(packet)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
