"""
Generates earthquakes.py: a plain, fully expanded, readable catalog.
The TauP calculation lives in build_catalog.py; the output file needs none of it.

    python write_catalog.py
"""
from build_catalog import EARTHQUAKES


def ts(t):
    return 'UTCDateTime("%s")' % t.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]


def val(v):
    return "None" if v is None else repr(v)


def make_tuple(m, ind):
    net, sta, loc, cha, a, b = m
    pad = " " * ind
    return (
        "(\n"
        f'{pad}    "{net}", "{sta}", "{loc}", "{cha}",\n'
        f"{pad}    {ts(a)},\n"
        f"{pad}    {ts(b)},\n"
        f"{pad})"
    )


def phase_block(eq, ph):
    d = eq[ph]
    sta = eq["station"]["code"].split(".")[1]
    f = d["frequency"]
    travel = round(d["arrival"][sta] - eq["general"]["origin"], 2)
    return f"""        "{ph}": {{
            "arrival": {{"{sta}": {ts(d["arrival"][sta])}}},   # theoretical (TauP, iasp91)
            "travel_time_s": {travel},
            "frequency": {{
                "min_hz": {val(f["min_hz"])},
                "max_hz": {val(f["max_hz"])},
                "dominant_hz": {val(f["dominant_hz"])},
                "frequency_distribution": None,   # fill with measure()
                "source": "{f["source"]}",
            }},
            "amplitude": None,
            "duration_s": {round(d["duration_s"], 1)},
            "make": {make_tuple(d["make"], 12)},
        }},
"""


def event_block(name, eq):
    g, s = eq["general"], eq["station"]
    sta = s["code"].split(".")[1]
    sp = round(eq["S"]["arrival"][sta] - eq["P"]["arrival"][sta], 2)
    rule = "-" * 70
    return f"""    # {rule}
    # {g["region"]}  |  Mw {g["magnitude"]}  |  {s["code"]} at {s["distance_deg"]} deg
    # {rule}
    "{name}": {{
        "general": {{
            "region": "{g["region"]}",
            "origin": {ts(g["origin"])},
            "latitude": {g["latitude"]},
            "longitude": {g["longitude"]},
            "depth_km": {g["depth_km"]},
            "magnitude": {val(g["magnitude"])},
        }},
        "station": {{
            "code": "{s["code"]}",
            "latitude": {s["latitude"]},
            "longitude": {s["longitude"]},
            "distance_deg": {s["distance_deg"]},
        }},
        "make": {make_tuple(eq["make"], 8)},   # whole event
{phase_block(eq, "P")}{phase_block(eq, "S")}        "sp_delay_s": {sp},
    }},
"""


HEADER = '''"""
EARTHQUAKES - 25 events, one chosen IU station each. Plain data, no computation.

    client = Client("EARTHSCOPE")
    eq = EARTHQUAKES["Tohoku_20110311"]
    client.get_waveforms(*eq["make"])          # whole event
    client.get_waveforms(*eq["P"]["make"])     # P window only
    client.get_waveforms(*eq["S"]["make"])     # S window only
    eq["P"]["arrival"]["COLA"]                 # P-wave timestamp at the station
    eq["S"]["arrival"]["COLA"]                 # S-wave timestamp at the station

Layout of every event:
    general      region, origin, latitude, longitude, depth_km, magnitude
    station      code, latitude, longitude, distance_deg
    make         (net, sta, loc, cha, start, end) for the whole event
    P / S        arrival {station: UTCDateTime}, travel_time_s, frequency,
                 amplitude, duration_s, make
    sp_delay_s   S minus P arrival time in seconds

Arrival times are theoretical (TauP, iasp91), not picks. Magnitudes and
locations are from memory of USGS values - verify before serious use.
Frequencies are a Brune estimate from magnitude; use measure() on real data.
Regenerate with: python write_catalog.py
"""
import numpy as np
from obspy import UTCDateTime
from scipy import signal

CLIENT = "EARTHSCOPE"

EARTHQUAKES = {
'''

FOOTER = '''}


def fetch(client, name, part="whole"):
    """part: 'whole', 'P' or 'S' -> Stream via client.get_waveforms."""
    eq = EARTHQUAKES[name]
    make = eq["make"] if part == "whole" else eq[part]["make"]
    return client.get_waveforms(*make)


def measure(tr, fmin=0.01, fmax=None):
    """Measure amplitude and frequency content of a Trace."""
    data = tr.data.astype(float) - np.mean(tr.data)
    fs = tr.stats.sampling_rate
    freqs, power = signal.welch(data, fs=fs, nperseg=min(len(data), 1024))
    keep = (freqs >= fmin) & (freqs <= (fmax or fs / 2))
    freqs, power = freqs[keep], power[keep]
    cum = np.cumsum(power) / np.sum(power)
    return {
        "min_hz": float(freqs[np.searchsorted(cum, 0.05)]),
        "max_hz": float(freqs[np.searchsorted(cum, 0.95)]),
        "dominant_hz": float(freqs[np.argmax(power)]),
        "frequency_distribution": (freqs, power),
        "source": "measured",
        "amplitude": float(np.max(np.abs(data))),
        "duration_s": float(tr.stats.endtime - tr.stats.starttime),
    }


def _fmt(t):
    return t.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]


def print_catalog():
    """One line per event: magnitude, station, distance, P and S timestamps."""
    print(f"{'event':24s} {'Mw':>4s} {'station':8s} {'deg':>5s}  "
          f"{'P arrival (UTC)':23s} {'S arrival (UTC)':23s} {'S-P s':>6s}")
    for name, eq in EARTHQUAKES.items():
        g, s = eq["general"], eq["station"]
        sta = s["code"].split(".")[1]
        mag = "-" if g["magnitude"] is None else g["magnitude"]
        print(f"{name:24s} {mag!s:>4} {s['code']:8s} {s['distance_deg']:5.1f}  "
              f"{_fmt(eq['P']['arrival'][sta]):23s} "
              f"{_fmt(eq['S']['arrival'][sta]):23s} {eq['sp_delay_s']:6.0f}")


if __name__ == "__main__":
    print_catalog()
'''

if __name__ == "__main__":
    body = "\n".join(event_block(n, e) for n, e in EARTHQUAKES.items())
    with open("earthquakes.py", "w") as fh:
        fh.write(HEADER + body + FOOTER)
    print("wrote earthquakes.py")
