"""Shared helpers for tools/build_unitXX.py (P.6 Health and PE).

L = teaching card, W = word card, X = book activity question, Q = speed quiz question, B = Practice / Unit Test question.
Every English text goes through T() so its Thai is remembered (see checks.py).
Quiz and test questions: the FIRST option is the right one (the site shuffles them), and the "why"
must name that right answer, so a script can check that the answer and the explanation agree.
"""
import json
import os
import re

from checks import TH, T, check_all, write_check_me

ROOT = os.path.join(os.path.dirname(__file__), "..")


def L(tag, title, tth, lines=(), page=None, examples=(), note=None, table=None, img=None):
    c = {"tag": tag, "title": T(title, tth)}
    if page:
        c["page"] = page
    if img:
        c["img"] = img
    if lines:
        c["lines"] = [T(a, b) for a, b in lines]
    if examples:
        c["examples"] = [T(a, b) for a, b in examples]
    if note:
        c["note"] = T(*note)
    if table:
        c["table"] = table
    return c


def W(w, th, d, dth, ex, exth, pos="noun", img=None, emoji="📝", hl=None):
    T(d, dth)
    T(ex, exth)
    out = {"w": w, "pos": pos, "th": th, "def": d, "ex": ex}
    if img:
        out["img"] = img
    else:
        out["emoji"] = emoji
    if hl:
        out["hl"] = hl
    return out


def X(ex, page, q, answer=None, kind="write", inst=None, hint=None, steps=None, why=None,
      choices=None, right=None, classNote=None, key=False):
    """One book activity. key=True means the answer is printed in the book's answer key."""
    item = {"ex": T(*ex), "page": page, "q": T(*q), "kind": kind}
    if inst:
        item["inst"] = T(*inst)
    if answer:
        item["answer"] = T(*answer)
    if hint:
        item["hint"] = T(*hint)
    if steps:
        item["steps"] = [T(a, b) for a, b in steps]
    if why:
        item["why"] = T(*why)
    if choices:
        item["choices"] = choices
        item["right"] = right
    if classNote:
        item["classNote"] = T(*classNote)
    if key:
        item["key"] = True
    return item


def opts(options):
    """options: list of (English, Thai). Thai is shown under each answer button."""
    return [T(a, b) for a, b in options]


def Q(q, qth, options, why, whyth):
    return {"q": T(q, qth), "options": opts(options), "why": T(why, whyth)}


def B(q, qth, options, why, whyth, src):
    return {"q": T(q, qth), "options": opts(options), "why": T(why, whyth), "src": src}


def M(a, ath, b, bth):
    """A match-game pair."""
    return [T(a, ath), T(b, bth)]


def sort(title, bins, items):
    """items: (English, Thai, group number, hint English, hint Thai)"""
    return {"title": T(*title), "bins": [T(*b) for b in bins],
            "items": [[T(a, ath), k, T(h, hth)] for a, ath, k, h, hth in items]}


CHECK = {"✓", "✗"}


def answer_checks(sections, bank):
    """The right answer (first option) must be named in its explanation. Returns a list of problems."""
    errs = []
    norm = lambda s: re.sub(r"[^a-z0-9 ]", " ", re.sub(r"<[^>]+>", " ", s.lower()))
    for q in [q for sec in sections for q in sec.get("quiz", [])] + bank:
        if True:
            right = norm(q["options"][0]).split()
            why = norm(q["why"])
            if not all(w in why.split() for w in right if len(w) > 2):
                errs.append(f"Right answer not named in the why: {q['q']!r} -> {q['options'][0]!r} / {q['why']!r}")
            for wrong in q["options"][1:]:
                if norm(wrong).strip() == norm(q["options"][0]).strip():
                    errs.append(f"Two options are the same: {q['q']!r}")
                ww = " " + " ".join(norm(wrong).split()) + " "
                if ww not in " " + " ".join(norm(q["options"][0]).split()) + " " and ww in " " + " ".join(why.split()) + " ":
                    errs.append(f"A WRONG option is named in the why (check the answer!): {q['q']!r} -> {wrong!r} / {q['why']!r}")
    return errs


def build(U, title, pages, sections, bank):
    unit = {"unit": U, "title": title, "pages": pages, "sections": sections}
    errs = answer_checks(sections, bank)
    if errs:
        raise SystemExit("❌ Problems found:\n" + "\n".join(errs))
    check_all(unit, bank, ROOT)
    out = os.path.join(ROOT, "content")
    dump = lambda name, data: json.dump(data, open(os.path.join(out, name), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    dump(f"unit{U}.json", unit)
    dump(f"bank{U}.json", {"questions": bank})
    dump(f"th{U}.json", TH)
    write_check_me(unit, U, os.path.join(out, "CHECK-ME.md"))
    n_ex = sum(len(s.get("book", [])) for s in sections)
    n_q = sum(len(s.get("quiz", [])) for s in sections)
    print(f"Unit {U}: {len(sections)} lessons, {n_ex} book activities, {n_q} quiz questions, {len(bank)} test questions, {len(TH)} Thai lines. All checks passed ✅")
