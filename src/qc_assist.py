"""Bonus QC assistant for Day 22 OMS: cross-pass comparison and OMS-Pose linking."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from html import escape
from pathlib import Path

from oms_lab.__main__ import _load_config
from oms_lab.match import match_boxes
from oms_lab.normalize import load_manifest_by_name, normalize_xml
from oms_lab.pose_score import score_pose
from oms_lab.qc import pose_scope
from oms_lab.schema import iou_pass_threshold


PERSON_COMPARE_ATTRS = ("age", "belt", "can_review")


def load_annotations(source: Path, manifest: dict[str, dict]) -> dict:
    """Load and merge one CVAT XML file or a directory of XML files without metadata checks."""
    xmls = sorted(source.rglob("*.xml")) if source.is_dir() else [source]
    if not xmls:
        raise FileNotFoundError(f"No XML files found in {source}")
    merged = {
        "images": [], "boxes": [], "poses": [], "warnings": [],
        "box_image_uids": set(), "pose_image_uids": set(),
    }
    seen_images: set[str] = set()
    for xml_path in xmls:
        payload = normalize_xml(xml_path, manifest, reject_metadata=False)
        is_pose_file = bool(payload["poses"]) or ("pose" in xml_path.stem.casefold() and not payload["boxes"])
        is_box_file = bool(payload["boxes"]) or not is_pose_file
        for img in payload["images"]:
            if is_box_file:
                merged["box_image_uids"].add(img["image_uid"])
            if is_pose_file:
                merged["pose_image_uids"].add(img["image_uid"])
            if img["file_name"] not in seen_images:
                seen_images.add(img["file_name"])
                merged["images"].append(img)
        merged["boxes"].extend(payload["boxes"])
        merged["poses"].extend(payload["poses"])
        merged["warnings"].extend(payload["warnings"])
    return merged


def _group_by_image(rows: list[dict]) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        grouped[row["image_uid"]].append(row)
    return grouped


def _compare_box_pair(p1: dict, p2: dict, iou_val: float, thresholds: dict) -> list[str]:
    """Return list of disagreement codes between two matched OMS boxes."""
    issues = []
    if p1.get("label") != p2.get("label"):
        issues.append(f"label:{p1.get('label')}!={p2.get('label')}")
    if p1.get("seat") != p2.get("seat"):
        issues.append(f"seat:{p1.get('seat')}!={p2.get('seat')}")
    if p1.get("label") == "person" and p2.get("label") == "person":
        for attr in PERSON_COMPARE_ATTRS:
            if p1.get(attr) != p2.get(attr):
                issues.append(f"{attr}:{p1.get(attr)}!={p2.get(attr)}")
    bar = iou_pass_threshold(p1["bbox"], thresholds)
    if bar is not None and iou_val + 1e-9 < bar:
        issues.append(f"iou:{iou_val:.3f}<{bar:.2f}")
    return issues


def _compare_pose_lists(
    file_name: str,
    p1_poses: list[dict],
    p2_poses: list[dict],
    thresholds: dict,
    disagreements: list[dict],
) -> dict:
    """Compare skeletons on a single image grouped by seat."""
    by_seat_1: dict[str, list[dict]] = defaultdict(list)
    by_seat_2: dict[str, list[dict]] = defaultdict(list)
    for pose in p1_poses:
        by_seat_1[str(pose.get("seat") or "")].append(pose)
    for pose in p2_poses:
        by_seat_2[str(pose.get("seat") or "")].append(pose)

    matched_scores = []
    for seat in sorted(set(by_seat_1) | set(by_seat_2)):
        l1 = by_seat_1.get(seat, [])
        l2 = by_seat_2.get(seat, [])
        for idx in range(max(len(l1), len(l2))):
            if idx >= len(l1):
                disagreements.append({
                    "image": file_name, "modality": "pose", "seat": seat,
                    "issue": "only_in_pass2", "severity_hint": "REVIEW",
                    "details": f"extra skeleton in pass 2 ({l2[idx]['annotation_uid']})",
                })
                continue
            if idx >= len(l2):
                disagreements.append({
                    "image": file_name, "modality": "pose", "seat": seat,
                    "issue": "only_in_pass1", "severity_hint": "REVIEW",
                    "details": f"missing skeleton in pass 2 ({l1[idx]['annotation_uid']})",
                })
                continue
            sk1, sk2 = l1[idx], l2[idx]
            s1 = pose_scope(sk1["points"])
            s2 = pose_scope(sk2["points"])
            score = score_pose(sk1["points"], sk2["points"], thresholds)
            matched_scores.append(score)
            diffs = []
            if s1 != s2:
                diffs.append(f"scope:{s1}!={s2}")
            if score["state_accuracy"] is not None and score["state_accuracy"] < 1.0:
                diffs.append(f"state_acc={score['state_accuracy']:.2f}")
            if score["visible_pck"] is not None and score["visible_pck"] < 1.0:
                diffs.append(f"vis_pck={score['visible_pck']:.2f}")
            if diffs:
                disagreements.append({
                    "image": file_name, "modality": "pose", "seat": seat,
                    "issue": "pose_diff", "severity_hint": "REVIEW",
                    "details": "; ".join(diffs),
                })
    return {
        "n_matched": len(matched_scores),
        "mean_state_acc": _mean_metric(matched_scores, "state_accuracy"),
        "mean_visible_pck": _mean_metric(matched_scores, "visible_pck"),
    }


def _mean_metric(scores: list[dict], key: str) -> float | None:
    vals = [row[key] for row in scores if row.get(key) is not None]
    if not vals:
        return None
    return round(sum(vals) / len(vals), 4)


def compare_passes(
    pass1: dict,
    pass2: dict,
    thresholds: dict,
) -> dict:
    """Compare pass-1 vs pass-2 annotations across all images present in pass 2."""
    p1_imgs = {row["image_uid"]: row["file_name"] for row in pass1["images"]}
    p2_imgs = {row["image_uid"]: row["file_name"] for row in pass2["images"]}
    p1_boxes_by_img = _group_by_image(pass1["boxes"])
    p2_boxes_by_img = _group_by_image(pass2["boxes"])
    p1_poses_by_img = _group_by_image(pass1["poses"])
    p2_poses_by_img = _group_by_image(pass2["poses"])

    disagreements: list[dict] = []
    oms_images = sorted(
        pass2.get("box_image_uids") or {uid for uid in p2_imgs if p2_boxes_by_img.get(uid)}
    )
    pose_images = sorted(
        pass2.get("pose_image_uids") or {uid for uid in p2_imgs if p2_poses_by_img.get(uid)}
    )

    oms_matched = 0
    oms_exact_ok = 0
    assoc_iou = float(thresholds["association_iou"])

    for uid in oms_images:
        fname = p2_imgs[uid]
        if uid not in p1_imgs:
            disagreements.append({
                "image": fname, "modality": "oms", "seat": "",
                "issue": "missing_in_pass1", "severity_hint": "ERROR",
                "details": "image present in pass 2 OMS but absent from pass 1",
            })
            continue
        linked = match_boxes(p1_boxes_by_img.get(uid, []), p2_boxes_by_img.get(uid, []), min_iou=assoc_iou)
        for pair in linked["matches"]:
            oms_matched += 1
            b1, b2 = pair["gold"], pair["pred"]
            diffs = _compare_box_pair(b1, b2, pair["iou"], thresholds)
            if not diffs:
                oms_exact_ok += 1
            else:
                disagreements.append({
                    "image": fname, "modality": "oms", "seat": str(b1.get("seat") or b2.get("seat") or ""),
                    "issue": "box_or_attr_diff", "severity_hint": "REVIEW",
                    "details": "; ".join(diffs),
                })
        for extra in linked["unmatched_gold"]:
            disagreements.append({
                "image": fname, "modality": "oms", "seat": str(extra.get("seat") or ""),
                "issue": "only_in_pass1", "severity_hint": "REVIEW",
                "details": f"{extra.get('label')} unmatched in pass 2",
            })
        for extra in linked["unmatched_pred"]:
            disagreements.append({
                "image": fname, "modality": "oms", "seat": str(extra.get("seat") or ""),
                "issue": "only_in_pass2", "severity_hint": "REVIEW",
                "details": f"{extra.get('label')} unmatched in pass 1",
            })

    pose_stats = []
    for uid in pose_images:
        fname = p2_imgs[uid]
        if uid not in p1_imgs:
            disagreements.append({
                "image": fname, "modality": "pose", "seat": "",
                "issue": "missing_in_pass1", "severity_hint": "ERROR",
                "details": "image present in pass 2 Pose but absent from pass 1",
            })
            continue
        pose_stats.append(_compare_pose_lists(
            fname, p1_poses_by_img.get(uid, []), p2_poses_by_img.get(uid, []), thresholds, disagreements,
        ))

    summary = {
        "n_oms_images_compared": len(oms_images),
        "n_oms_boxes_matched": oms_matched,
        "n_oms_exact_agreement": oms_exact_ok,
        "oms_agreement_rate": None if oms_matched == 0 else round(oms_exact_ok / oms_matched, 4),
        "n_pose_images_compared": len(pose_images),
        "n_pose_skeletons_matched": sum(row["n_matched"] for row in pose_stats),
        "n_disagreements": len(disagreements),
    }
    return {"summary": summary, "disagreements": disagreements}


def check_oms_pose_links(
    oms_payload: dict,
    pose_payload: dict,
    manifest: dict[str, dict],
    seat_map: dict,
) -> dict:
    """Verify OMS person boxes and Pose 17 skeletons match across images and seats."""
    oms_imgs = {row["image_uid"]: row["file_name"] for row in oms_payload["images"]}
    pose_imgs = {row["image_uid"]: row["file_name"] for row in pose_payload["images"]}
    observable = {seat for seat, state in seat_map["seats"].items() if state == "observable"}

    persons_by_key: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for box in oms_payload["boxes"]:
        if box.get("label") == "person":
            persons_by_key[(box["image_uid"], str(box.get("seat") or ""))].append(box)

    poses_by_key: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for pose in pose_payload["poses"]:
        poses_by_key[(pose["image_uid"], str(pose.get("seat") or ""))].append(pose)

    links: list[dict] = []
    counts = defaultdict(int)

    for uid, fname in sorted(pose_imgs.items(), key=lambda item: item[1]):
        row = manifest.get(fname, {})
        if row and row.get("pose_required") is False:
            counts["unexpected_pose_image"] += 1
            links.append({
                "image_uid": uid, "box_annotation_id": "", "pose_annotation_id": "",
                "person_uid": "", "seat": "", "link_status": "UNEXPECTED_POSE_IMAGE", "reviewer": "",
            })

    for fname, row in sorted(manifest.items()):
        if row.get("pose_required") is True and row.get("split") == "work":
            uid = row["image_uid"]
            if uid not in pose_imgs:
                counts["missing_pose_required_image"] += 1
                links.append({
                    "image_uid": uid, "box_annotation_id": "", "pose_annotation_id": "",
                    "person_uid": "", "seat": "", "link_status": "MISSING_POSE_IMAGE", "reviewer": "",
                })

    for (uid, seat), skels in sorted(poses_by_key.items()):
        cands = persons_by_key.get((uid, seat), [])
        for idx, sk in enumerate(skels):
            if seat not in observable:
                status = "INVALID_SEAT"
                box_id = ""
            elif not cands:
                status = "ORPHAN_SKELETON"
                box_id = ""
            elif len(cands) > 1:
                status = "AMBIGUOUS_DUP_SEAT"
                box_id = "|".join(b["annotation_uid"] for b in cands)
            else:
                status = "LINKED_OK"
                box_id = cands[0]["annotation_uid"]
            counts[status] += 1
            links.append({
                "image_uid": uid,
                "box_annotation_id": box_id,
                "pose_annotation_id": sk["annotation_uid"],
                "person_uid": f"{uid}-{seat}-{idx + 1}",
                "seat": seat,
                "link_status": status,
                "reviewer": "",
            })

    for (uid, seat), cands in sorted(persons_by_key.items()):
        fname = oms_imgs.get(uid, "")
        is_pose_req = manifest.get(fname, {}).get("pose_required") is True
        if not is_pose_req:
            continue
        skels = poses_by_key.get((uid, seat), [])
        if len(skels) < len(cands):
            for box in cands[len(skels):]:
                counts["MISSING_SKELETON_CANDIDATE"] += 1
                links.append({
                    "image_uid": uid,
                    "box_annotation_id": box["annotation_uid"],
                    "pose_annotation_id": "",
                    "person_uid": f"{uid}-{seat}",
                    "seat": seat,
                    "link_status": "MISSING_SKELETON_CANDIDATE",
                    "reviewer": "",
                })

    summary = {
        "n_links_checked": len(links),
        "counts": dict(counts),
        "has_blocking_errors": (
            counts.get("ORPHAN_SKELETON", 0) > 0 or counts.get("INVALID_SEAT", 0) > 0
        ),
    }
    return {"summary": summary, "links": links}


def write_compare_outputs(result: dict, out_dir: Path) -> None:
    """Write JSON, CSV, and HTML outputs for cross-pass comparison."""
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "agreement_summary.json").write_text(
        json.dumps(result["summary"], indent=2, ensure_ascii=False), encoding="utf-8",
    )
    with (out_dir / "disagreements.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("image", "modality", "seat", "issue", "severity_hint", "details"))
        for row in result["disagreements"]:
            writer.writerow((
                row["image"], row["modality"], row["seat"],
                row["issue"], row["severity_hint"], row["details"],
            ))
    rows_html = "".join(
        f"<tr><td>{escape(r['image'])}</td><td>{escape(r['modality'])}</td>"
        f"<td>{escape(r['seat'])}</td><td>{escape(r['issue'])}</td>"
        f"<td>{escape(r['severity_hint'])}</td><td>{escape(r['details'])}</td></tr>"
        for r in result["disagreements"]
    )
    html = (
        "<!DOCTYPE html><meta charset='utf-8'><title>Cross-Pass QC</title>"
        "<h1>Cross-Pass Agreement Report</h1>"
        f"<pre>{escape(json.dumps(result['summary'], indent=2, ensure_ascii=False))}</pre>"
        "<table border='1' cellpadding='4'><tr><th>image</th><th>modality</th><th>seat</th>"
        f"<th>issue</th><th>severity</th><th>details</th></tr>{rows_html}</table>"
    )
    (out_dir / "agreement_report.html").write_text(html, encoding="utf-8")


def write_link_outputs(result: dict, out_dir: Path) -> None:
    """Write link summary JSON and person_links.csv matching oms_lab normalize format."""
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "link_summary.json").write_text(
        json.dumps(result["summary"], indent=2, ensure_ascii=False), encoding="utf-8",
    )
    with (out_dir / "person_links.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("image_uid", "box_annotation_id", "pose_annotation_id", "person_uid", "seat", "link_status", "reviewer"))
        for row in result["links"]:
            writer.writerow((
                row["image_uid"], row["box_annotation_id"], row["pose_annotation_id"],
                row["person_uid"], row["seat"], row["link_status"], row["reviewer"],
            ))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="src.qc_assist")
    sub = parser.add_subparsers(dest="cmd", required=True)

    comp = sub.add_parser("compare-passes", help="Compare pass-1 vs independent pass-2 OMS/Pose XMLs")
    comp.add_argument("--pass1", required=True, help="Pass-1 XML file or directory")
    comp.add_argument("--pass2", required=True, help="Pass-2 XML file or directory")
    comp.add_argument("--manifest", required=True, help="Path to work/images.jsonl")
    comp.add_argument("--config", default="config/lab.yaml")
    comp.add_argument("--out", required=True)

    link = sub.add_parser("link-check", help="Verify OMS person box <-> Pose 17 skeleton links")
    link.add_argument("--oms", required=True, help="OMS XML file or directory")
    link.add_argument("--pose", required=True, help="Pose XML file or directory")
    link.add_argument("--manifest", required=True, help="Path to work/images.jsonl")
    link.add_argument("--config", default="config/lab.yaml")
    link.add_argument("--out", required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    cfg = _load_config(args.config)
    manifest = load_manifest_by_name(Path(args.manifest))
    if args.cmd == "compare-passes":
        p1 = load_annotations(Path(args.pass1), manifest)
        p2 = load_annotations(Path(args.pass2), manifest)
        res = compare_passes(p1, p2, cfg["_thresholds"])
        write_compare_outputs(res, Path(args.out))
        print(json.dumps(res["summary"], ensure_ascii=False))
        return 0
    if args.cmd == "link-check":
        oms_pl = load_annotations(Path(args.oms), manifest)
        pose_pl = load_annotations(Path(args.pose), manifest)
        res = check_oms_pose_links(oms_pl, pose_pl, manifest, cfg["_seat_map"])
        write_link_outputs(res, Path(args.out))
        print(json.dumps(res["summary"], ensure_ascii=False))
        return 5 if res["summary"]["has_blocking_errors"] else 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
