"""Turn framework request lists into one consolidated request per control owner."""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA, OUT = ROOT / "data", ROOT / "output"
FRAMEWORKS = {"soc2": "SOC 2", "iso27001": "ISO 27001", "hipaa": "HIPAA"}


def read(name):
    with open(DATA / name, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def load():
    requests = {}
    for key, label in FRAMEWORKS.items():
        for row in read(f"requests_{key}.csv"):
            if row["request_id"] in requests:
                raise SystemExit(f"Duplicate request id: {row['request_id']}")
            requests[row["request_id"]] = {**row, "framework": label}
    owners = {r["owner_id"]: r["owner"] for r in read("owners.csv")}
    evidence = {r["evidence_id"]: r for r in read("evidence_items.csv")}

    mapping, confidence = {}, {}
    for row in read("mappings_first_pass.csv"):
        mapping[row["request_id"]] = row["evidence_id"]
        confidence[row["request_id"]] = row["confidence"]

    corrections = []
    for row in read("corrections.csv"):
        rid = row["request_id"].strip()
        new, reason = row["new_evidence_id"].strip(), (row["reason"] or "").strip()
        if rid not in requests or new not in evidence or not reason:
            raise SystemExit(f"Bad correction (check ids and give a reason): {row}")
        corrections.append((rid, mapping[rid], new, reason))
        mapping[rid] = new

    if set(mapping) != set(requests):
        raise SystemExit(f"Unmapped or unknown requests: {set(mapping) ^ set(requests)}")
    unknown = set(mapping.values()) - set(evidence)
    if unknown:
        raise SystemExit(f"Unknown evidence ids: {unknown}")
    return requests, owners, evidence, mapping, confidence, corrections


def consolidate(mapping):
    grouped = defaultdict(list)
    for rid, ev in mapping.items():
        grouped[ev].append(rid)
    return grouped


def main():
    requests, owners, evidence, mapping, confidence, corrections = load()
    grouped = consolidate(mapping)
    OUT.mkdir(exist_ok=True)

    rows, by_owner = [], defaultdict(list)
    for ev in sorted(grouped):
        item, ids = evidence[ev], sorted(grouped[ev])
        wants = sorted({requests[i]["wants"] for i in ids})
        frameworks = sorted({requests[i]["framework"] for i in ids})
        check = "yes" if len(wants) > 1 else ""
        rows.append([owners[item["owner_id"]], ev, item["title"], "; ".join(frameworks),
                     "; ".join(wants), check, "; ".join(ids)])
        by_owner[item["owner_id"]].append((ev, item, ids, wants))
    write_csv(OUT / "consolidated_requests.csv",
              ["owner", "evidence_id", "ask", "frameworks", "wants", "check_scope", "source_requests"], rows)

    for owner_id, asks in by_owner.items():
        lines = [f"# Audit evidence request: {owners[owner_id]}", "",
                 f"{len(asks)} items. Send each once; it is reused across frameworks.", ""]
        for ev, item, ids, wants in asks:
            lines += [f"## {ev}: {item['title']}", "", f"Needed as: {', '.join(wants)}", ""]
            lines += [f"- {requests[i]['framework']} {requests[i]['control_ref']} ({i}): {requests[i]['request']}"
                      for i in ids]
            lines.append("")
        (OUT / f"request_{owner_id}.md").write_text("\n".join(lines), encoding="utf-8")

    order = {"low": 0, "medium": 1, "high": 2}
    write_csv(OUT / "review_sheet.csv",
              ["request_id", "framework", "confidence", "request", "wants", "mapped_to", "evidence_title"],
              [[i, r["framework"], confidence[i], r["request"], r["wants"], mapping[i], evidence[mapping[i]]["title"]]
               for i, r in sorted(requests.items(), key=lambda kv: (order[confidence[kv[0]]], mapping[kv[0]]))])

    headline = f"{len(requests)} requests became {len(grouped)} asks across {len(by_owner)} owners"
    result = [f"**{headline}**" + ("" if corrections else " (first pass, not yet human reviewed)"), ""]
    if corrections:
        result += ["| Request | Was | Now | Why |", "|---|---|---|---|"]
        result += [f"| {r} | {a} | {b} | {why} |" for r, a, b, why in corrections]
    else:
        result.append("No human corrections recorded yet.")
    readme = ROOT / "README.md"
    block = "<!-- results:start -->\n" + "\n".join(result) + "\n<!-- results:end -->"
    text = readme.read_text(encoding="utf-8")
    readme.write_text(re.sub(r"<!-- results:start -->.*<!-- results:end -->", lambda _: block, text, flags=re.S),
                      encoding="utf-8")
    print(headline)
    print(f"Human corrections: {len(corrections)}")


if __name__ == "__main__":
    main()
