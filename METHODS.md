# Counting vehicles on US-101

Run from the repository root with Python 3.13.

```sh
python -m pip install numpy==2.3.3 pandas==2.3.2 scipy==1.16.2 matplotlib==3.10.7 matplotlib-inline==0.2.2 nbclient==0.11.0 nbformat==5.11.1 ipykernel==7.4.0
python verify.py
```

[verify.py](verify.py) runs [study.ipynb](study.ipynb) offline in a fresh kernel. It checks for ten PNG outputs and compares printed results and plain-text tables exactly, so package versions and display settings matter. It does not compare plot pixels.

## Data and credits

[extended.csv](extended.csv) contains 22,774 positions sampled at 10 Hz. I used timestamps to separate the recordings, then split each into ten-second windows.

[us101.csv](us101.csv) is the pilot subset through frame 1099 without lane IDs. I had already reviewed A0, B0 and C0 before testing the trackers. [reference.csv](reference.csv) gives each crossing vehicle's first downstream frame relative to frame 1000 in those windows. The notebook checks these 79 events and derives the full reference from the same coordinates as the tracker.

[Download the filtered rows](https://data.transportation.gov/resource/8ect-6jqj.csv?%24select=global_time%2Cframe_id%2Cvehicle_id%2Clocal_x%2Clocal_y%2Clane_id&%24where=location%20%3D%20%27us-101%27%20AND%20frame_id%20BETWEEN%201000%20AND%201399%20AND%20local_y%20BETWEEN%20850%20AND%201150&%24order=global_time%2Cvehicle_id&%24limit=50000) from the NGSIM API using this query:

```sql
SELECT global_time, frame_id, vehicle_id, local_x, local_y, lane_id
WHERE location = 'us-101' AND frame_id BETWEEN 1000 AND 1399
  AND local_y BETWEEN 850 AND 1150
ORDER BY global_time, vehicle_id
LIMIT 50000
```

For each new recording, pass `stream(g)` a table with unique row indices, integer frame number `t` and coordinates `local_x` and `local_y` in feet. Use `len(events(link(stream(g)), line=1000, sign=1))` to count forward crossings.

[Source credits](CREDITS.md)
