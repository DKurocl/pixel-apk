"""Keep the raw scanner strict. Block new findings outside the reviewed windows."""
import json
from pathlib import Path
import sys


def main(report_path, findings_path):
    films = json.loads(Path(report_path).read_text(encoding="utf8"))
    findings = json.loads(Path(findings_path).read_text(encoding="utf8"))
    expected = {"choice-change", "fab-collapse", "fab-expand", "number-tick", "page-back",
                "page-forward", "predictive-back-cancel", "predictive-back-commit", "snackbar-in",
                "snackbar-out", "switch-toggle", "symbol-gesture", "tab-bar", "tab-page",
                "pixel-b1", "pixel-b2", "load-first", "load-refresh", "load-busy"}
    names = [film["name"] for film in films]
    failed = set(names) != expected or len(names) != len(expected)
    if failed: print("Film inventory differs:", sorted(expected.symmetric_difference(names)))
    for film in films:
        for issue in film["violations"]:
            window = findings.get(film["name"], {}).get(issue["rule"])
            allowed = (window and window["from_ms"] <= issue["t_ms"] <= window["to_ms"]
                       and window.get("minimum", 0) <= issue["value"] <= window.get("maximum", 1))
            print("REVIEWED" if allowed else "NEW", film["name"], issue)
            if not allowed: failed = True
    missing = set(findings) - {film["name"] for film in films}
    if missing:
        print("Missing reviewed films:", sorted(missing))
    return int(failed or bool(missing))


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
