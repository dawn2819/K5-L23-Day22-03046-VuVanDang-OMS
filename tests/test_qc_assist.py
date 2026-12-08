import csv
import json
from pathlib import Path

import yaml

from oms_lab.xmlio import write_images_xml
from src.qc_assist import check_oms_pose_links, compare_passes, main as qc_main

ROOT = Path(__file__).resolve().parents[1]
SEAT = json.loads((ROOT / "config/seat_maps/zoe_rear.json").read_text(encoding="utf-8"))
THR = yaml.safe_load((ROOT / "config/thresholds.yaml").read_text(encoding="utf-8"))


def _pts(state="visible", dx=0.0):
    return [{"id": i, "state": state, "x": 100.0 + i * 2 + dx, "y": 100.0 + i * 2} for i in range(1, 18)]


def _box(uid, seat="S3", label="person", age="adult", belt="not_fastened", can_review=False, bbox=None):
    row = {
        "image_uid": "u1",
        "annotation_uid": uid,
        "label": label,
        "bbox": bbox or [10.0, 10.0, 120.0, 220.0],
        "seat": seat,
        "occluded": False,
    }
    if label == "person":
        row.update({"age": age, "belt": belt, "can_review": can_review})
    return row


def test_compare_passes_detects_attr_extra_and_pose_diffs():
    p1 = {
        "images": [{"image_uid": "u1", "file_name": "d22_wa08.jpg"}],
        "boxes": [
            _box("b1", seat="S3", age="child", can_review=True),
            _box("b2", seat="S5", bbox=[500.0, 20.0, 800.0, 400.0]),
        ],
        "poses": [{"image_uid": "u1", "annotation_uid": "p1", "seat": "S3", "points": _pts()}],
        "box_image_uids": {"u1"},
        "pose_image_uids": {"u1"},
    }
    p2 = {
        "images": [{"image_uid": "u1", "file_name": "d22_wa08.jpg"}],
        "boxes": [
            _box("b1b", seat="S3", age="adult", can_review=False),
            _box("b3b", seat="S4", label="item", bbox=[350.0, 200.0, 450.0, 300.0]),
        ],
        "poses": [{"image_uid": "u1", "annotation_uid": "p2", "seat": "S3", "points": _pts(dx=12.0)}],
        "box_image_uids": {"u1"},
        "pose_image_uids": {"u1"},
    }
    res = compare_passes(p1, p2, THR)
    issues = {row["issue"] for row in res["disagreements"]}
    assert res["summary"]["n_oms_boxes_matched"] == 1
    assert res["summary"]["n_oms_exact_agreement"] == 0
    assert {"box_or_attr_diff", "only_in_pass1", "only_in_pass2", "pose_diff"}.issubset(issues)


def test_compare_passes_empty_cabin_detects_only_in_pass1():
    p1 = {
        "images": [{"image_uid": "u1", "file_name": "d22_wa06.jpg"}],
        "boxes": [_box("b1", seat="S3", label="item")],
        "poses": [],
        "box_image_uids": {"u1"},
        "pose_image_uids": set(),
    }
    p2 = {
        "images": [{"image_uid": "u1", "file_name": "d22_wa06.jpg"}],
        "boxes": [],
        "poses": [],
        "box_image_uids": {"u1"},
        "pose_image_uids": set(),
    }
    res = compare_passes(p1, p2, THR)
    assert res["summary"]["n_oms_images_compared"] == 1
    assert res["summary"]["n_pose_images_compared"] == 0
    assert len(res["disagreements"]) == 1
    assert res["disagreements"][0]["issue"] == "only_in_pass1"


def test_check_oms_pose_links_flags_orphan_and_missing_candidates():
    manifest = {
        "d22_wa01.jpg": {"image_uid": "u1", "file_name": "d22_wa01.jpg", "split": "work", "pose_required": True},
        "d22_wa02.jpg": {"image_uid": "u2", "file_name": "d22_wa02.jpg", "split": "work", "pose_required": False},
    }
    oms = {
        "images": [{"image_uid": "u1", "file_name": "d22_wa01.jpg"}],
        "boxes": [
            _box("b1", seat="S3"),
            _box("b2", seat="S5", bbox=[500.0, 20.0, 800.0, 400.0]),
        ],
    }
    pose = {
        "images": [
            {"image_uid": "u1", "file_name": "d22_wa01.jpg"},
            {"image_uid": "u2", "file_name": "d22_wa02.jpg"},
        ],
        "poses": [
            {"image_uid": "u1", "annotation_uid": "p1", "seat": "S3", "points": _pts()},
            {"image_uid": "u1", "annotation_uid": "p2", "seat": "S4", "points": _pts()},
        ],
    }
    res = check_oms_pose_links(oms, pose, manifest, SEAT)
    statuses = [row["link_status"] for row in res["links"]]
    assert res["summary"]["has_blocking_errors"] is True
    assert "LINKED_OK" in statuses
    assert "ORPHAN_SKELETON" in statuses
    assert "MISSING_SKELETON_CANDIDATE" in statuses
    assert "UNEXPECTED_POSE_IMAGE" in statuses


def test_cli_end_to_end_on_xml_fixtures(tmp_path):
    manifest_path = tmp_path / "images.jsonl"
    manifest_path.write_text(
        json.dumps({
            "image_uid": "u1", "file_name": "d22_wa01.jpg", "width": 960, "height": 640,
            "split": "work", "pose_required": True,
        }) + "\n",
        encoding="utf-8",
    )
    img_oms = {
        "name": "d22_wa01.jpg", "width": 960, "height": 640,
        "boxes": [{
            "label": "person", "bbox": [50, 50, 300, 500], "occluded": False,
            "attributes": {"seat": "S3", "age": "adult", "belt": "not_fastened", "can_review": "false"},
        }],
    }
    img_pose = {
        "name": "d22_wa01.jpg", "width": 960, "height": 640,
        "poses": [{
            "label": "person", "attributes": {"seat": "S3"},
            "points": [{"id": i, "state": "visible", "x": 100.0 + i, "y": 100.0 + i} for i in range(1, 18)],
        }],
    }
    p1_dir = tmp_path / "p1"
    p2_dir = tmp_path / "p2"
    write_images_xml([img_oms], p1_dir / "oms.xml")
    write_images_xml([img_pose], p1_dir / "pose.xml")
    write_images_xml([img_oms], p2_dir / "oms.xml")
    write_images_xml([img_pose], p2_dir / "pose.xml")

    out_links = tmp_path / "out_links"
    out_comp = tmp_path / "out_comp"
    assert qc_main([
        "link-check", "--oms", str(p1_dir / "oms.xml"), "--pose", str(p1_dir / "pose.xml"),
        "--manifest", str(manifest_path), "--config", str(ROOT / "config/lab.yaml"), "--out", str(out_links),
    ]) == 0
    assert qc_main([
        "compare-passes", "--pass1", str(p1_dir), "--pass2", str(p2_dir),
        "--manifest", str(manifest_path), "--config", str(ROOT / "config/lab.yaml"), "--out", str(out_comp),
    ]) == 0
    with (out_links / "person_links.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 1 and rows[0]["link_status"] == "LINKED_OK"
    summary = json.loads((out_comp / "agreement_summary.json").read_text(encoding="utf-8"))
    assert summary["oms_agreement_rate"] == 1.0
    assert summary["n_disagreements"] == 0
