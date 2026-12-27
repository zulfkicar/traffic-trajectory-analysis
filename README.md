# Vehicle Counting and Trajectory Tracking on US-101

If one car crosses a line just as another leaves the camera’s view, the number of visible cars stays the same. A traffic counter that only looks for increases will miss the crossing.

I used 22,774 recorded positions from [US-101](CREDITS.md) to test three ways of tracking vehicles. I counted the crossings using the vehicle IDs, then hid the IDs and asked each tracker to count again.

## Matching vehicles between frames

The recordings give a position every tenth of a second. The simplest tracker matched each observation to the nearest previous position. The other two predicted where the car would move next. One took the closest match first. The other matched all cars in a frame together so that one choice didn’t leave another car without a match.

![With a five-foot limit, linking 4 to 3 first leaves no match for 0. Linking 0 to 3 and 4 to 7 keeps both tracks.](assignment.svg)

In this [two-car example](study.ipynb), the closest match is only one foot away. Taking it leaves a seven-foot gap for the other car, beyond the five-foot limit. Matching both cars together solves the [assignment problem](https://arxiv.org/abs/1602.00763) with two three-foot links.

## What the counts missed

Counting increases alone missed **58 of 290 crossings**. All three trackers found all 290 when every position was visible.

![Three vehicles approaching the counting line](paths.png)

I then hid a 16-foot strip around the line and allowed each tracker to lose sight of a car for three frames. The nearest-position tracker could search only 14 feet, so it missed every crossing. With motion prediction, matching all vehicles together found 131 crossings. Matching them one at a time found 130. But when I required the same vehicle ID on both sides, the counts were 125 and 126. A better total didn’t mean better tracking.

In one ten-second example with noisy positions, the tracker reported exactly 25 crossings. It had missed two vehicles and counted two others twice.

[Notebook](study.ipynb) · [Data and methods](METHODS.md) · [Source and credits](CREDITS.md)
