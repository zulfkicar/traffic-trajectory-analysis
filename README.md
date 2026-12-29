# Vehicle Counting and Trajectory Tracking on US-101

*Computer vision · Multi-object tracking*

In one ten-second test with noise added to the positions, my tracker reported exactly 25 crossings. It missed two cars and counted two others twice. The total was correct, but the tracks were wrong.

I used 22,774 recorded vehicle positions from three stretches of time on [US-101](CREDITS.md) to study how these errors arise. The recordings give a position and a vehicle ID every tenth of a second. I used the IDs to establish which cars crossed the counting line, then hid them from the trackers.

[Open the notebook](study.ipynb) · [Data and methods](METHODS.md)

## Counting vehicles and tracking their paths

![Three vehicles approaching the counting line](paths.png)

One way to count crossings is to watch how many cars are on the far side of the line. If a car crosses just as another leaves the monitored area, that number stays the same. Counting only increases missed **58 of 290 crossings**.

I compared three ways of linking positions between frames. The first chose the nearest previous position. The second predicted where each vehicle would move and took the closest match first. The third used the same motion predictions but chose all the matches in a frame together.

## Why the nearest match can be wrong

![With a five-foot limit, linking 4 to 3 first leaves no match for 0. Linking 0 to 3 and 4 to 7 keeps both tracks.](assignment.svg)

In this [two-car example](study.ipynb), the closest match is only one foot away. Taking it leaves a seven-foot gap for the other car, beyond the five-foot limit. Matching both cars together solves the [assignment problem](https://arxiv.org/abs/1602.00763) with two three-foot links.

## Testing the tracks when positions are missing

All three trackers found all 290 crossings when every position was visible. I then hid a 16-foot strip around the line and allowed a gap of up to three frames. The nearest-position tracker could search only 14 feet, so its matching rule could not bridge the strip.

| Motion-based method | Crossings credited | Same vehicle ID on both sides | Different IDs |
|---|---:|---:|---:|
| Closest match first | 130 | 126 | 4 |
| All matches together | 131 | 125 | 6 |

Matching vehicles together earned one more crossing credit. When I required the two ends of a crossing to belong to the same recorded vehicle, it earned one fewer. The difference is small, but it shows why checking identities matters when evaluating a tracker.

[Source recordings and credits](CREDITS.md)
