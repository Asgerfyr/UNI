"""
EARTHQUAKES: ét stort objekt med 25 hændelser, hver med en valgt IU-station.

Alt er klar til get_waveforms - tuplerne har præcis argumenterne
(network, station, location, channel, starttime, endtime):

    client = Client("EARTHSCOPE")
    eq = EARTHQUAKES["Tohoku_20110311"]
    st_hele = client.get_waveforms(*eq["make"])        # hele hændelsen
    st_p    = client.get_waveforms(*eq["P"]["make"])   # kun P-fasen
    st_s    = client.get_waveforms(*eq["S"]["make"])   # kun S-fasen
    # eller: st_p = fetch(client, "Tohoku_20110311", "P")

Hvis din make_earthquake tager andre argumenter, så ret kun _window().

Ankomsttider (P, S) er teoretiske (TauP, iasp91) beregnet ud fra hændelse og
station - ikke picks. Magnitude/lokation er fra hukommelsen af USGS-katalog-
værdier, så verificér dem før du bruger dem til noget alvorligt. Frekvensfelterne
er et Brune-estimat ud fra magnitude (se _brune_fc) og skal erstattes af målte
værdier - brug measure() på de hentede data.
"""
import numpy as np
from obspy import UTCDateTime
from obspy.geodetics import locations2degrees
from obspy.taup import TauPyModel
from scipy import signal

CLIENT = "EARTHSCOPE"
_model = TauPyModel(model="iasp91")

# Station: (lat, lon, location, channel) - IU/GSN-stationer, vertikal bredbånd.
# Ret location/channel hvis en station bruger andre koder (eller brug wildcards).
STATIONS = {
    "IU.ANMO": (34.946, -106.457, "00", "BHZ"),
    "IU.ANTO": (39.868, 32.793, "00", "BHZ"),
    "IU.BBSR": (32.371, -64.696, "00", "BHZ"),
    "IU.COLA": (64.874, -147.862, "00", "BHZ"),
    "IU.COR": (44.586, -123.305, "00", "BHZ"),
    "IU.CTAO": (-20.088, 146.254, "00", "BHZ"),
    "IU.FURI": (8.895, 38.680, "00", "BHZ"),
    "IU.GUMO": (13.589, 144.868, "00", "BHZ"),
    "IU.HKT": (29.962, -95.838, "00", "BHZ"),
    "IU.HNR": (-9.439, 159.948, "00", "BHZ"),
    "IU.KBS": (78.915, 11.938, "00", "BHZ"),
    "IU.KIP": (21.423, -158.015, "00", "BHZ"),
    "IU.KONO": (59.649, 9.598, "00", "BHZ"),
    "IU.LVC": (-22.613, -68.911, "00", "BHZ"),
    "IU.MIDW": (28.216, -177.370, "00", "BHZ"),
    "IU.NWAO": (-32.928, 117.239, "00", "BHZ"),
    "IU.OTAV": (0.238, -78.451, "00", "BHZ"),
    "IU.RSSD": (44.121, -104.036, "00", "BHZ"),
    "IU.SAML": (-8.949, -63.183, "00", "BHZ"),
    "IU.SJG": (18.109, -66.150, "00", "BHZ"),
    "IU.TATO": (24.974, 121.497, "00", "BHZ"),
    "IU.TRQA": (-38.057, -61.979, "00", "BHZ"),
    "IU.TUC": (32.310, -110.785, "00", "BHZ"),
    "IU.ULN": (47.865, 107.053, "00", "BHZ"),
}


def _window(net, sta, loc, cha, start, end):
    """Tuplen til client.get_waveforms(...) / make_earthquake(...)."""
    return (net, sta, loc, cha, start, end)


def _brune_fc(mw, beta_kms=3.5, stress_drop_mpa=3.0):
    """Brune-hjørnefrekvens (Hz) ud fra momentmagnitude - grov størrelsesorden."""
    m0 = 10 ** (1.5 * mw + 9.1)                       # N*m
    return 0.49 * beta_kms * 1e3 * (stress_drop_mpa * 1e6 / m0) ** (1 / 3)


def _freq_from_mag(mw, factor=1.0):
    fc = _brune_fc(mw) * factor
    return {
        "min_hz": round(max(0.01, fc / 10), 4),
        "max_hz": round(min(20.0, max(1.0, fc * 10)), 3),
        "dominant_hz": round(fc, 4),
        "frequency_distribution": None,               # (freqs, power) fra measure()
        "source": "brune_estimate",
    }


def _event(origin, lat, lon, depth_km, mw, station, region):
    net, sta = station.split(".")
    slat, slon, loc, cha = STATIONS[station]
    dist = locations2degrees(lat, lon, slat, slon)

    def first(phases):
        arr = _model.get_travel_times(depth_km, dist, phase_list=phases)
        return arr[0].time

    origin = UTCDateTime(origin)
    p = origin + first(["P", "p", "Pn", "Pdiff", "PKP"])
    s = origin + first(["S", "s", "Sn", "Sdiff", "SKS"])
    w = lambda a, b: _window(net, sta, loc, cha, a, b)

    p_start, p_end = p - 10, min(p + 60, s - 1)
    s_start, s_end = s - 5, s + 90
    return {
        "general": {
            "region": region, "origin": origin, "latitude": lat,
            "longitude": lon, "depth_km": depth_km, "magnitude": mw,
        },
        "station": {"code": station, "latitude": slat, "longitude": slon,
                    "distance_deg": round(dist, 2)},
        "make": w(p - 60, s + 600),                   # hele hændelsen
        "P": {
            "arrival": {sta: p},
            "frequency": _freq_from_mag(mw, factor=1.5),
            "amplitude": None,
            "duration_s": p_end - p_start,
            "make": w(p_start, p_end),
        },
        "S": {
            "arrival": {sta: s},
            "frequency": _freq_from_mag(mw),
            "amplitude": None,
            "duration_s": s_end - s_start,
            "make": w(s_start, s_end),
        },
    }


# (nøgle, region, origin UTC, lat, lon, dybde km, Mw, station)
_CATALOG = [
    ("Tohoku_20110311",        "Tohoku, Japan",           "2011-03-11T05:46:24", 38.297, 142.373, 29.0, 9.1, "IU.COLA"),
    ("Sumatra_20041226",       "Sumatra-Andaman",         "2004-12-26T00:58:53", 3.295, 95.982, 30.0, 9.1, "IU.CTAO"),
    ("Maule_20100227",         "Maule, Chile",            "2010-02-27T06:34:11", -35.846, -72.719, 35.0, 8.8, "IU.SAML"),
    ("Iquique_20140401",       "Iquique, Chile",          "2014-04-01T23:46:47", -19.610, -70.769, 25.0, 8.2, "IU.OTAV"),
    ("Kaikoura_20161113",      "Kaikoura, New Zealand",   "2016-11-13T11:02:56", -42.737, 173.054, 15.0, 7.8, "IU.CTAO"),
    ("Gorkha_20150425",        "Gorkha, Nepal",           "2015-04-25T06:11:25", 28.231, 84.731, 8.0, 7.8, "IU.ULN"),
    ("Haiti_20100112",         "Haiti",                   "2010-01-12T21:53:10", 18.443, -72.571, 13.0, 7.0, "IU.HKT"),
    ("Kahramanmaras_20230206", "Kahramanmaras, Turkey",   "2023-02-06T01:17:35", 37.226, 37.014, 10.0, 7.8, "IU.KONO"),
    ("Ridgecrest_20190706",    "Ridgecrest, California",  "2019-07-06T03:19:53", 35.770, -117.599, 8.0, 7.1, "IU.RSSD"),
    ("Wenchuan_20080512",      "Wenchuan, China",         "2008-05-12T06:28:01", 31.002, 103.322, 19.0, 7.9, "IU.ULN"),
    ("AlaskaPen_20210729",     "Alaska Peninsula",        "2021-07-29T06:15:49", 55.364, -157.888, 35.0, 8.2, "IU.KIP"),
    ("Chiapas_20170908",       "Chiapas, Mexico",         "2017-09-08T04:49:19", 15.022, -93.899, 47.0, 8.2, "IU.SJG"),
    ("Ecuador_20160416",       "Ecuador",                 "2016-04-16T23:58:36", 0.382, -79.922, 21.0, 7.8, "IU.LVC"),
    ("Samoa_20090929",         "Samoa",                   "2009-09-29T17:48:10", -15.489, -172.095, 18.0, 8.1, "IU.HNR"),
    ("Okhotsk_20130524",       "Sea of Okhotsk (dyb)",    "2013-05-24T05:44:49", 54.874, 153.281, 598.0, 8.3, "IU.ULN"),
    ("Fiji_20180906",          "Fiji (dyb)",              "2018-09-06T15:49:18", -18.113, -178.153, 600.0, 7.9, "IU.MIDW"),
    ("Noto_20240101",          "Noto, Japan",             "2024-01-01T07:10:09", 37.486, 137.271, 10.0, 7.5, "IU.TATO"),
    ("Morocco_20230908",       "Al Haouz, Morocco",       "2023-09-08T22:11:01", 31.055, -8.386, 19.0, 6.8, "IU.ANTO"),
    ("LAquila_20090406",       "L'Aquila, Italy",         "2009-04-06T01:32:39", 42.334, 13.334, 9.0, 6.3, "IU.KBS"),
    ("Christchurch_20110222",  "Christchurch, NZ",        "2011-02-22T23:51:42", -43.583, 172.680, 5.0, 6.2, "IU.NWAO"),
    ("Denali_20021103",        "Denali, Alaska",          "2002-11-03T22:12:41", 63.517, -147.444, 4.0, 7.9, "IU.ANMO"),
    ("Peru_20190526",          "Peru (mellemdyb)",        "2019-05-26T07:41:15", -5.812, -75.270, 123.0, 8.0, "IU.TRQA"),
    ("Solomon_20070401",       "Solomon Islands",         "2007-04-01T20:39:56", -8.466, 157.043, 24.0, 8.1, "IU.GUMO"),
    ("HaidaGwaii_20121028",    "Haida Gwaii, Canada",     "2012-10-28T03:04:08", 52.788, -132.101, 14.0, 7.8, "IU.TUC"),
    ("Nabro_20110830",         "Nabro, Eritrea",          "2011-08-30T16:57:05", 13.2888, 41.6744, 3.4, None, "IU.FURI"),
]

EARTHQUAKES = {}
for _key, _region, _o, _la, _lo, _d, _m, _st in _CATALOG:
    # Nabro har ingen magnitude i kataloget - brug en grov værdi til
    # frekvensestimatet, så objektet stadig er komplet.
    EARTHQUAKES[_key] = _event(_o, _la, _lo, _d, _m if _m is not None else 4.5,
                               _st, _region)
    if _m is None:
        EARTHQUAKES[_key]["general"]["magnitude"] = None


def fetch(client, name, part="whole"):
    """part: 'whole', 'P' eller 'S' -> Stream via client.get_waveforms."""
    eq = EARTHQUAKES[name]
    make = eq["make"] if part == "whole" else eq[part]["make"]
    return client.get_waveforms(*make)


def measure(tr, fmin=0.01, fmax=None):
    """Mål amplitude og frekvensindhold på en Trace, så de reelle værdier kan
    skrives ind i P/S-blokken i stedet for estimatet."""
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


if __name__ == "__main__":
    for name, eq in EARTHQUAKES.items():
        g, s = eq["general"], eq["station"]
        print(f"{name:24s} M{g['magnitude']}  {s['code']:8s} {s['distance_deg']:6.1f}°  "
              f"P-S {(eq['S']['arrival'][s['code'][3:]] - eq['P']['arrival'][s['code'][3:]]):6.0f}s")
