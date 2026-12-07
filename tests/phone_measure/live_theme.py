"""Exercise the generated Design Lab on a disposable Android emulator."""
import argparse
import json
import re
import subprocess as sp
import time
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np


def run(*args):
    return sp.check_output(args, text=True, timeout=45).strip()


def check_frames(movie):
    width, height = 192, 320
    # Centre crop excludes navigation and status bars. Passthrough keeps encoded frame count.
    raw = sp.check_output(["ffmpeg", "-v", "error", "-i", str(movie), "-vf",
        f"crop=iw*0.9:ih*0.8,scale={width}:{height}", "-fps_mode", "passthrough",
        "-pix_fmt", "gray", "-f", "rawvideo", "-"], timeout=90)
    frames = np.frombuffer(raw, dtype=np.uint8).reshape(-1, height, width)
    if len(frames) < 3:
        raise RuntimeError("Too few encoded frames")
    bad = [i for i, frame in enumerate(frames) if frame.max() <= 6 or frame.min() >= 249]
    if bad:
        raise RuntimeError(f"Plain black or white capture at frame {bad}")
    return len(frames)


def exercise(apk, output):
    devices = re.findall(r"^(emulator-\d+)\s+device$", run("adb", "devices"), re.M)
    if len(devices) != 1:
        raise RuntimeError(f"Expected one emulator, found {devices}")
    prefix = ["adb", "-s", devices[0]]

    def adb(*args):
        return run(*prefix, *args)

    if adb("shell", "getprop", "ro.kernel.qemu") != "1" and adb("shell", "getprop", "ro.boot.qemu") != "1":
        raise RuntimeError("Requires an emulator")
    output.mkdir(parents=True, exist_ok=True)
    def nodes():
        adb("shell", "uiautomator", "dump", "/data/local/tmp/gallery.xml")
        return list(ET.fromstring(adb("shell", "cat", "/data/local/tmp/gallery.xml")).iter("node"))

    def find(predicate):
        deadline = time.monotonic() + 32
        while time.monotonic() < deadline:
            for node in nodes():
                if predicate(node.attrib):
                    return node.attrib
        raise RuntimeError("Gallery node missing: " + str([(n.get("text"), n.get("content-desc")) for n in nodes()]))

    def tap(node):
        left, top, right, bottom = map(int, re.findall(r"-?\d+", node["bounds"]))
        adb("shell", "input", "tap", str((left+right)//2), str((top+bottom)//2))

    def snapshot(theme):
        marker = find(lambda n: n.get("content-desc", "").startswith("Gallery " + theme + " "))
        pos = list(map(int, marker["content-desc"].split()[2:]))
        find(lambda n: n.get("text") == "PixelSample")
        if pos == [0, 0]:
            raise RuntimeError(f"List did not scroll: {pos}")
        return pos

    adb("shell", "cmd", "uimode", "night", "no")
    adb("install", "-r", str(apk))
    adb("shell", "am", "start", "-W", "-n", "ua.olex.lab/.MainActivity", "--ez", "theme_continuity", "true")
    find(lambda n: n.get("text") == "Edit item")
    listing = find(lambda n: n.get("scrollable") == "true")
    left, top, right, bottom = map(int, re.findall(r"-?\d+", listing["bounds"]))
    x = str((left + right) // 2)
    height = bottom - top
    for attempt in range(3):
        adb("shell", "input", "swipe", x, str(top + height*3//4), x, str(top + height//4), "350")
        time.sleep(1)
        entries = [n.get("text", "") for n in nodes()]
        if any(re.fullmatch(r"Entry \d+", label) for label in entries) and "Entry 1" not in entries:
            break
    else:
        raise RuntimeError("Could not establish a scrolled list before opening the sheet")
    tap(find(lambda n: n.get("text") == "Edit item"))
    tap(find(lambda n: n.get("class") == "android.widget.EditText"))
    adb("shell", "input", "text", "PixelSample")
    # Toggle the keyboard closed only if it is actually visible.
    if "mInputShown=true" in adb("shell", "dumpsys", "input_method"):
        adb("shell", "input", "keyevent", "KEYCODE_BACK")
    initial = snapshot("light")
    results = []
    for theme, mode in (("dark", "yes"), ("light", "no")):
        remote = "/sdcard/gallery-" + theme + ".mp4"
        movie = output / (theme + ".mp4")
        recorder = sp.Popen([*prefix, "shell", "screenrecord", "--size", "480x800",
                              "--time-limit", "8", remote])
        try:
            time.sleep(1.5)
            if recorder.poll() is not None:
                raise RuntimeError("Recorder failed to start")
            adb("shell", "cmd", "uimode", "night", mode)
            pos = snapshot(theme)
            if pos != initial:
                raise RuntimeError(f"Scroll position changed: {initial} -> {pos}")
            if recorder.wait(timeout=15):
                raise RuntimeError("Recorder failed")
        finally:
            if recorder.poll() is None:
                recorder.terminate()
        adb("pull", remote, str(movie))
        results.append({"theme": theme, "index_and_offset_px": pos, "encoded_frames": check_frames(movie)})
    print(json.dumps(results, indent=2))
    (output / "result.json").write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    exercise(args.apk, args.output)
