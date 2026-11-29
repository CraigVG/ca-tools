"""builds_on.py - the published work a table row builds on.

Every row of table/ca_table.csv has a field builds_on: the ids of the
methods its construction uses, from table/references.csv, separated by
semicolons, and for a method of the submitter's own the word new followed
by a link to where it is described. Examples:

    cphf-smc2006;fuse-ckrs2010
    new https://arxiv.org/abs/2601.01234
    new https://github.com/someone/repo;fuse-ckrs2010

references.csv has the columns id, keywords, reference, doi. keywords is a
case-insensitive regular expression that matches the usual names of the
method, used to suggest ids from a construction text. Standard library only.
"""
import csv
import os
import re

HEADER = ["id", "keywords", "reference", "doi"]
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"^(https?://\S+|doi:\S+|arXiv:\S+)$")
# ids that name where an array came from rather than a method; they may be
# listed, but are never suggested or filled in automatically
SOURCE_IDS = {"web-colbourn", "web-tj"}


def load(table_dir):
    """id -> dict(id, keywords (compiled), reference, doi), in file order."""
    path = os.path.join(table_dir, "references.csv")
    refs = {}
    if not os.path.isfile(path):
        return refs
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != HEADER:
            raise SystemExit("table/references.csv header is %s, expected %s"
                             % (reader.fieldnames, HEADER))
        for r in reader:
            refs[r["id"]] = dict(id=r["id"], reference=r["reference"], doi=r["doi"],
                                 keywords=re.compile(r["keywords"], re.I) if r["keywords"] else None)
    return refs


def parse(value, refs):
    """Split a builds_on value. Returns (ids, links, errors): ids known to
    references.csv, links given after 'new', and what is wrong."""
    ids, links, errors = [], [], []
    for part in (value or "").split(";"):
        part = part.strip()
        if not part:
            continue
        if part == "new" or part.startswith("new "):
            link = part[3:].strip()
            if not LINK_RE.match(link):
                errors.append("'new' must be followed by a link to where the method is "
                              "described (https://..., doi:... or arXiv:...), got %r" % part)
            else:
                links.append(link)
        elif part in refs:
            if part not in ids:
                ids.append(part)
        elif ID_RE.match(part):
            errors.append("%r is not an id in table/references.csv; if the method is "
                          "missing there, say so in the pull request and it will be added" % part)
        else:
            errors.append("%r is neither an id from table/references.csv nor 'new' "
                          "with a link" % part)
    if not ids and not links and not errors:
        errors.append("builds_on is empty: list the ids of the methods used, from "
                      "table/references.csv, or write 'new' and a link")
    return ids, links, errors


def suggest(text, refs):
    """Ids whose keywords match a construction text (sources excluded)."""
    out = []
    for rid, r in refs.items():
        if rid in SOURCE_IDS or r["keywords"] is None:
            continue
        if r["keywords"].search(text or ""):
            out.append(rid)
    return out


def citation(rid, refs):
    r = refs[rid]
    if r["doi"] and r["doi"] not in r["reference"]:
        doi = r["doi"]
        return "%s, %s" % (r["reference"], doi if doi.startswith("arXiv:") else "doi:" + doi)
    return r["reference"]


CA_RE = re.compile(r"\bCA\(\s*(\d+)\s*;\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)")
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s,;()\"<>]+", re.I)


def from_start(text, refs, rows, me=None):
    """The ids a named starting array carries: for every CA(N; t, k, v) in text that is a row of the table
    (other than the claim itself, me = (N, t, k, v)), the ids its row builds on and the reference whose DOI
    its source names (its deposit or paper). Sources (SOURCE_IDS) are left out."""
    if not rows:
        return []
    by_doi = {}
    for rid, r in refs.items():
        if r.get("doi"):
            by_doi[r["doi"].lower().rstrip(".")] = rid
    out = []
    for m in CA_RE.finditer(text or ""):
        key = tuple(int(x) for x in m.groups())
        if me and key == tuple(int(x) for x in me):
            continue
        N, t, k, v = key
        for r in rows:
            try:
                if (int(r["N"]), int(r["t"]), int(r["k"]), int(r["v"])) != (N, t, k, v):
                    continue
            except (KeyError, ValueError):
                continue
            for x in (r.get("builds_on") or "").split(";"):
                x = x.strip()
                if x in refs and x not in SOURCE_IDS and x not in out:
                    out.append(x)
            src = (r.get("source_detail") or "") + " " + (r.get("snapshot_id") or "")
            for d in DOI_RE.findall(src):
                rid = by_doi.get(d.lower().rstrip("."))
                if rid and rid not in SOURCE_IDS and rid not in out:
                    out.append(rid)
    return out


def check(value, construction, refs, rows=None, text=None, me=None):
    """For a submitted claim: (normalized value, errors, warnings, new_links). The known methods the
    construction text names, and what a starting array named in the text carries (from_start, when the
    table rows are given), are added to builds_on (since 2026-11-28), each addition reported."""
    ids, links, errors = parse(value, refs)
    warnings = []
    named = [s for s in suggest(construction, refs) if s not in ids]
    if named:
        ids += named
        warnings.append("added %s: the construction text names %s"
                        % (", ".join(named), "this method" if len(named) == 1 else "these methods"))
    start = [s for s in from_start(text if text is not None else construction, refs, rows, me) if s not in ids]
    if start:
        ids += start
        warnings.append("added %s: carried by the starting array the submission names (its methods and source)"
                        % ", ".join(start))
    norm = ";".join(ids + ["new " + l for l in links])
    return norm, errors, warnings, links
