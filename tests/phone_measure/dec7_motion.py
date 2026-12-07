"""Export numeric VFR measurements from local Pixel clips. Never writes images."""
import argparse
import csv
from pathlib import Path

import cv2
import numpy as np
from frames import frames

# Coordinates below refer to the 1344 x 2992 capture, not the scaled analysis grid.
def crop(im, left, top, right, bottom):
    return im[top//8:bottom//8, left//8:right//8]


def median(im, *box):
    return float(np.median(crop(im, *box)))


def editor(im):
    centre = np.median(im[:,75:93], axis=1).astype(float)
    sides = np.maximum(np.median(im[:,60:68],axis=1), np.median(im[:,100:108],axis=1))
    ridge = np.minimum(centre-sides, centre - (np.roll(centre,-2)+np.roll(centre,2))/2)
    ridge[:138] = 0
    # Bottom bar and gesture handle can form a second ridge. Leave that part of the
    # trajectory unresolved when the sheet is hidden or has just entered the viewport.
    ridge[333:] = 0
    y = int(np.argmax(ridge))
    return {"handle_y_px": y*8+4 if ridge[y]>=17 else None, "handle_luma_score": round(float(ridge[y]),2),
            "exposed_card_luma": median(im,830,620,945,672),
            "title_luma_p98": round(float(np.percentile(im[25:43,4:74],98)),2)}


def swipe(im):
    row = crop(im,48,680,1296,696).mean(0)
    xs = np.flatnonzero((row>95) & (row<212))
    span = int(np.ptp(xs)+1)*8 if len(xs)>8 else 0
    return {"delete_first_x_px": 48+int(xs[0])*8 if span else None,"delete_span_px": span,
            "message_luma": median(im,450,2260,800,2320),
            "empty_ink_count": int((crop(im,420,1330,934,1620)>65).sum())}


def menu(im):
    region = crop(im,704,375,1304,1184)
    n, _, stats, _ = cv2.connectedComponentsWithStats((region>27).astype("uint8"))
    box = stats[1 + np.argmax(stats[1:,4])] if n>1 else [0]*5
    if box[2] < 20 or box[3] < 6:
        box = [0]*5
    return {"menu_visible_w_px": int(box[2])*8, "menu_visible_h_px": int(box[3])*8,
            "eight_luma": median(im,426,1744,459,1784), "multiply_luma": median(im,1108,1744,1152,1784)}


def settings(im):
    return {"row_luma": median(im,760,1650,820,1710), "dialog_underlay_luma": median(im,900,600,960,660),
            "dialog_text_contrast": round(float(crop(im,140,990,1000,1180).std()),2)}


def light(im):
    return {"left_margin_luma": median(im,4,1530,24,1610), "right_margin_luma": median(im,1312,1530,1336,1610),
            "title_edge_luma": median(im,44,240,88,288)}


def export(clip, dest):
    roles = {"065140":editor,"065329":swipe,"065410":menu,"065444":settings,"065512":light}
    feature = roles[clip.name.split("-")[2]]
    t, images = frames(str(clip),0,100,.125)
    with dest.open("w",newline="") as out:
        rows = ({"pts_s":round(float(pts),6), **feature(im)} for pts,im in zip(t,images))
        writer = csv.DictWriter(out,fieldnames=["pts_s",*feature(images[0])])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip",type=Path)
    parser.add_argument("out",type=Path)
    a=parser.parse_args()
    export(a.clip,a.out)
