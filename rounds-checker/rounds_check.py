#!/usr/bin/env python3
"""rounds_check.py -- kiem tra ket qua vong da chot + ket qua cuoi cho cac
bai nop make.fun cua CHINH BAN, dung API key cua CHINH BAN.

Doc file cau hinh liet ke cac bai nop ban muon theo doi (slug +
submission_id), chay `makefun rounds <slug> --json` cho tung slug, roi
so voi file ket qua da ghi. In ra JSON cac ket qua MOI da chot.

Mot vong chi tinh la DA CHOT khi no xuat hien trong `results[]` cua
rounds (co judged_at). KHONG BAO GIO ghi so tam (provisional).

Ket qua cuoi chi tinh khi API tra `status == "resolved"` VA `winner`
la dict co `submissionId` VA `resolvedAt` khac null. `resultsOut=true`
hay `resultCard` co san RIENG LE CHUA phai ket qua cuoi.

Ma thoat: 0 = ok (co the co ket qua moi); 2 = khong chac chan (loi CLI /
API, signed_in false) -- xem nhu "chua biet, khong ghi gi".

Su dung:
  python3 rounds_check.py --config config.json [--record] [--test-file test.json]
  --record     ghi them ket qua moi vao file ket qua da ghi
  --test-file  che do thu: JSON dang
               {"rounds": {slug: <rounds json>},
                "finals": {slug: <competition json>},
                "leaderboards": {slug: <leaderboard json>}}
               Slug nao khong co trong override thi dung ket qua rong
               thay vi goi live.
"""
import json
import subprocess
import sys
import time
from datetime import datetime, timezone


def run_rounds(rounds_command, slug):
    """Chay rounds --json cho 1 slug. Tra dict. Loi -> raise."""
    p = subprocess.run(rounds_command + ["rounds", slug, "--json"],
                       capture_output=True, text=True, timeout=120)
    if p.returncode != 0:
        raise RuntimeError("rounds %s rc=%d: %s"
                           % (slug, p.returncode, p.stderr.strip()[:200]))
    try:
        return json.loads(p.stdout)
    except ValueError as e:
        raise RuntimeError("rounds %s JSON xau: %s" % (slug, e))


def get_json(url):
    """GET JSON bang curl; gap 429 lui lai toi da 3 lan. Loi -> raise."""
    last_err = None
    for attempt in range(1, 4):
        p = subprocess.run(
            ["curl", "-s", "--max-time", "20", "-w", "\n%{http_code}", url],
            capture_output=True, text=True)
        body, _, code = p.stdout.rpartition("\n")
        try:
            status = int(code.strip())
        except ValueError:
            status = 0
        if status == 200:
            try:
                return json.loads(body)
            except ValueError as e:
                last_err = "JSON xau: %s" % e
        elif status == 429:
            last_err = "HTTP 429"
            if attempt < 3:
                time.sleep(5)
                continue
        else:
            last_err = "HTTP %s (curl rc=%d)" % (status, p.returncode)
        if attempt < 3:
            time.sleep(2 * attempt)
    raise RuntimeError("khong doc duoc %s: %s" % (url, last_err))


def load_json_file(path, default):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        return default
    except Exception as e:
        raise RuntimeError("khong doc duoc %s: %s" % (path, e))


def main():
    argv = sys.argv[1:]
    def opt(name):
        return argv[argv.index(name) + 1] if name in argv else None
    config_path = opt("--config")
    test_file = opt("--test-file")
    do_record = "--record" in argv
    if not config_path:
        print("LOI: can --config <file>", file=sys.stderr)
        return 2
    try:
        config = load_json_file(config_path, None)
        if not isinstance(config, dict):
            raise RuntimeError("cau hinh khong phai JSON object")
    except Exception as e:
        print("LOI: %s" % e, file=sys.stderr)
        return 2

    rounds_command = config.get("rounds_command") or ["makefun"]
    api_base = (config.get("api_base") or "https://make.fun/api").rstrip("/")
    recorded_path = config.get("recorded_file") or "results.json"
    entries = config.get("entries") or []
    if not entries:
        print("LOI: cau hinh khong co entries nao", file=sys.stderr)
        return 2

    test = {}
    if test_file:
        try:
            test = load_json_file(test_file, None)
        except Exception as e:
            print("LOI: test file xau: %s" % e, file=sys.stderr)
            return 2

    try:
        recorded = load_json_file(recorded_path, {"results": [], "finals": []})
    except Exception as e:
        print("LOI: %s" % e, file=sys.stderr)
        return 2
    known_results = list(recorded.get("results") or [])
    known_finals = set(recorded.get("finals") or [])

    # Chi xet bai cua minh, theo submission_id.
    tracked = {}  # submission_id -> entry
    slugs = []
    for e in entries:
        sid = e.get("submission_id")
        if sid:
            tracked[sid] = e
        slug = e.get("slug")
        if slug and slug not in slugs:
            slugs.append(slug)

    def already_recorded(slug, sid, rnd, rank, score, total):
        for r in known_results:
            if (r.get("slug") == slug and r.get("submission_id") == sid
                    and r.get("round") == rnd and r.get("rank") == rank
                    and r.get("score") == score
                    and r.get("total") == total):
                return True
        return False

    now = datetime.now(timezone.utc)
    new_round_results = []
    new_final_results = []
    untracked = []
    signed_in_all = True
    try:
        for slug in slugs:
            label = next((e.get("label") for e in entries
                          if e.get("slug") == slug), slug)
            # --- (1) rounds: ket qua vong da chot ---
            if test:
                rounds = (test.get("rounds") or {}).get(
                    slug, {"signed_in": True, "blind_rounds": None,
                           "results": [], "entries": []})
            else:
                rounds = run_rounds(rounds_command, slug)
            if not rounds.get("signed_in"):
                signed_in_all = False
                raise RuntimeError("rounds %s: signed_in false" % slug)
            entries_by_sid = {e.get("submission_id"): e
                              for e in (rounds.get("entries") or [])}
            for res in (rounds.get("results") or []):
                rnd = res.get("round")
                for ent in (res.get("entries") or []):
                    sid = ent.get("submission_id")
                    info = entries_by_sid.get(sid) or {}
                    rank, score = ent.get("rank"), ent.get("score")
                    total = res.get("field")
                    if sid in tracked:
                        if already_recorded(slug, sid, rnd, rank, score,
                                            total):
                            continue
                        new_round_results.append({
                            "slug": slug, "label": label,
                            "submission_id": sid, "round": rnd,
                            "rank": rank, "score": score, "total": total,
                            "judged_at": res.get("judged_at"),
                        })
                    else:
                        untracked.append({
                            "slug": slug, "submission_id": sid,
                            "round": rnd,
                            "title": info.get("title"),
                            "received_at": info.get("received_at"),
                        })
            # --- (2) ket qua cuoi qua API public ---
            if slug in known_finals:
                continue
            if test:
                comp = (test.get("finals") or {}).get(
                    slug, {"status": "open", "winner": None,
                           "resolvedAt": None})
                board = (test.get("leaderboards") or {}).get(slug)
            else:
                comp = get_json("%s/competitions/%s" % (api_base, slug))
                board = None
            winner = comp.get("winner")
            if not (comp.get("status") == "resolved"
                    and isinstance(winner, dict)
                    and winner.get("submissionId")
                    and comp.get("resolvedAt")):
                continue
            # Tim bai cua minh trong bang cuoi de lay hang/diem.
            my_sids = {e.get("submission_id") for e in entries
                       if e.get("slug") == slug}
            if board is None and not test:
                lb_url = ((comp.get("leaderboard") or {}).get("url")
                          or ("/api/competitions/%s/leaderboard" % slug))
                if lb_url.startswith("/"):
                    lb_url = "https://make.fun" + lb_url
                try:
                    board = get_json(lb_url)
                except Exception as e:
                    raise RuntimeError("leaderboard %s loi: %s" % (slug, e))
            me = None
            if isinstance(board, dict):
                rank_key = board.get("rank_key")
                rows = board.get("entries") or []
                for row in rows:
                    if row.get("submission_id") in my_sids:
                        vals = row.get("values") or {}
                        me = {
                            "submission_id": row.get("submission_id"),
                            "rank": row.get("rank"),
                            "score": vals.get(rank_key) if rank_key else None,
                            "total": len(rows),
                        }
                        break
            new_final_results.append({
                "slug": slug, "label": label,
                "winner": {
                    "handle": winner.get("handle"),
                    "placement": winner.get("placement"),
                    "amount_usd": winner.get("amountUsd"),
                    "submission_id": winner.get("submissionId"),
                    "title": winner.get("title"),
                },
                "resolved_at": comp.get("resolvedAt"),
                "me": me,
            })
    except Exception as e:
        print("LOI: %s" % e, file=sys.stderr)
        return 2

    out = {
        "scanned_at": now.isoformat(), "signed_in": signed_in_all,
        "slugs_checked": slugs,
        "new_round_results": new_round_results,
        "new_final_results": new_final_results,
        "untracked": untracked,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if do_record and (new_round_results or new_final_results):
        recorded["results"] = known_results + [
            {"slug": r["slug"], "submission_id": r["submission_id"],
             "round": r["round"], "rank": r["rank"], "score": r["score"],
             "total": r["total"]} for r in new_round_results]
        recorded["finals"] = sorted(known_finals
                                    | {f["slug"] for f in new_final_results})
        with open(recorded_path, "w", encoding="utf-8") as fh:
            json.dump(recorded, fh, ensure_ascii=False, indent=2)
        print("da ghi them: %d ket_qua_vong, %d ket_qua_chung_cuoc"
              % (len(new_round_results), len(new_final_results)),
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
