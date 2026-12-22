# Counting vehicles on US-101

A camera can show the same number of vehicles in two frames even as traffic moves past a counting line. I used recorded vehicle positions on US-101 to test how many crossings a simple count misses and whether tracking individual vehicles recovers them.

In two consecutive frames, I counted 11 vehicles downstream of the line. One vehicle had crossed just as another left the road segment. Across twelve ten-second windows, adding up increases in the downstream count missed **58 of 290 crossings (20%)**.

![Three vehicles approach the counting line, shown from above and over time](paths.png)

## Does tracking help?

I used 22,774 positions from three US-101 recordings. I counted crossings using vehicle IDs, then hid the IDs and linked positions across frames. This tests tracking after detection, not detection from video.

All three trackers found all 290 crossings. When I hid a 16-foot strip around the line and allowed three missing frames, nearest-neighbour matching found none. Predicting motion recovered 130 crossings with greedy matching and 131 with joint assignment, an approach also used in [SORT](https://arxiv.org/abs/1602.00763).

With simulated noise, one window had exactly the right total of 25. Checking individual vehicles showed that the tracker missed two and counted two others twice.

## Quick start

[Open the notebook](study.ipynb) to see the plots and results. To rerun it, use Python 3.13 in a fresh virtual environment from the repository root:

```sh
python -m pip install numpy==2.3.3 pandas==2.3.2 scipy==1.16.2 matplotlib==3.10.7 matplotlib-inline==0.2.2 nbclient==0.11.0 nbformat==5.11.1 ipykernel==7.4.0
python verify.py
```

The data are included. The offline check expects ten figures and 29 matching text and table outputs. See [methods and data selection](METHODS.md).

## Data credits

US Department of Transportation, Federal Highway Administration, [Next Generation Simulation (NGSIM) Vehicle Trajectories and Supporting Data](https://data.transportation.gov/Automobiles/Next-Generation-Simulation-NGSIM-Vehicle-Trajector/8ect-6jqj/data). The extracts, derived tables and figures are shared under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). See [credits and changes](CREDITS.md).
