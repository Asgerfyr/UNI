"""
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
    # ----------------------------------------------------------------------
    # Tohoku, Japan  |  Mw 9.1  |  IU.COLA at 47.44 deg
    # ----------------------------------------------------------------------
    "Tohoku_20110311": {
        "general": {
            "region": "Tohoku, Japan",
            "origin": UTCDateTime("2011-03-11T05:46:24.000"),
            "latitude": 38.297,
            "longitude": 142.373,
            "depth_km": 29.0,
            "magnitude": 9.1,
        },
        "station": {
            "code": "IU.COLA",
            "latitude": 64.874,
            "longitude": -147.862,
            "distance_deg": 47.44,
        },
        "make": (
            "IU", "COLA", "00", "BHZ",
            UTCDateTime("2011-03-11T05:53:55.804"),
            UTCDateTime("2011-03-11T06:11:48.965"),
        ),   # whole event
        "P": {
            "arrival": {"COLA": UTCDateTime("2011-03-11T05:54:55.804")},   # theoretical (TauP, iasp91)
            "travel_time_s": 511.8,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0097,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "COLA", "00", "BHZ",
                UTCDateTime("2011-03-11T05:54:45.804"),
                UTCDateTime("2011-03-11T05:55:55.804"),
            ),
        },
        "S": {
            "arrival": {"COLA": UTCDateTime("2011-03-11T06:01:48.965")},   # theoretical (TauP, iasp91)
            "travel_time_s": 924.97,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0065,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "COLA", "00", "BHZ",
                UTCDateTime("2011-03-11T06:01:43.965"),
                UTCDateTime("2011-03-11T06:03:18.965"),
            ),
        },
        "sp_delay_s": 413.16,
    },

    # ----------------------------------------------------------------------
    # Sumatra-Andaman  |  Mw 9.1  |  IU.CTAO at 54.58 deg
    # ----------------------------------------------------------------------
    "Sumatra_20041226": {
        "general": {
            "region": "Sumatra-Andaman",
            "origin": UTCDateTime("2004-12-26T00:58:53.000"),
            "latitude": 3.295,
            "longitude": 95.982,
            "depth_km": 30.0,
            "magnitude": 9.1,
        },
        "station": {
            "code": "IU.CTAO",
            "latitude": -20.088,
            "longitude": 146.254,
            "distance_deg": 54.58,
        },
        "make": (
            "IU", "CTAO", "00", "BHZ",
            UTCDateTime("2004-12-26T01:07:18.378"),
            UTCDateTime("2004-12-26T01:25:56.575"),
        ),   # whole event
        "P": {
            "arrival": {"CTAO": UTCDateTime("2004-12-26T01:08:18.378")},   # theoretical (TauP, iasp91)
            "travel_time_s": 565.38,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0097,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "CTAO", "00", "BHZ",
                UTCDateTime("2004-12-26T01:08:08.378"),
                UTCDateTime("2004-12-26T01:09:18.378"),
            ),
        },
        "S": {
            "arrival": {"CTAO": UTCDateTime("2004-12-26T01:15:56.575")},   # theoretical (TauP, iasp91)
            "travel_time_s": 1023.58,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0065,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "CTAO", "00", "BHZ",
                UTCDateTime("2004-12-26T01:15:51.575"),
                UTCDateTime("2004-12-26T01:17:26.575"),
            ),
        },
        "sp_delay_s": 458.2,
    },

    # ----------------------------------------------------------------------
    # Maule, Chile  |  Mw 8.8  |  IU.SAML at 28.27 deg
    # ----------------------------------------------------------------------
    "Maule_20100227": {
        "general": {
            "region": "Maule, Chile",
            "origin": UTCDateTime("2010-02-27T06:34:11.000"),
            "latitude": -35.846,
            "longitude": -72.719,
            "depth_km": 35.0,
            "magnitude": 8.8,
        },
        "station": {
            "code": "IU.SAML",
            "latitude": -8.949,
            "longitude": -63.183,
            "distance_deg": 28.27,
        },
        "make": (
            "IU", "SAML", "00", "BHZ",
            UTCDateTime("2010-02-27T06:39:00.859"),
            UTCDateTime("2010-02-27T06:54:45.419"),
        ),   # whole event
        "P": {
            "arrival": {"SAML": UTCDateTime("2010-02-27T06:40:00.859")},   # theoretical (TauP, iasp91)
            "travel_time_s": 349.86,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0137,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "SAML", "00", "BHZ",
                UTCDateTime("2010-02-27T06:39:50.859"),
                UTCDateTime("2010-02-27T06:41:00.859"),
            ),
        },
        "S": {
            "arrival": {"SAML": UTCDateTime("2010-02-27T06:44:45.419")},   # theoretical (TauP, iasp91)
            "travel_time_s": 634.42,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0091,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "SAML", "00", "BHZ",
                UTCDateTime("2010-02-27T06:44:40.419"),
                UTCDateTime("2010-02-27T06:46:15.419"),
            ),
        },
        "sp_delay_s": 284.56,
    },

    # ----------------------------------------------------------------------
    # Iquique, Chile  |  Mw 8.2  |  IU.OTAV at 21.23 deg
    # ----------------------------------------------------------------------
    "Iquique_20140401": {
        "general": {
            "region": "Iquique, Chile",
            "origin": UTCDateTime("2014-04-01T23:46:47.000"),
            "latitude": -19.61,
            "longitude": -70.769,
            "depth_km": 25.0,
            "magnitude": 8.2,
        },
        "station": {
            "code": "IU.OTAV",
            "latitude": 0.238,
            "longitude": -78.451,
            "distance_deg": 21.23,
        },
        "make": (
            "IU", "OTAV", "00", "BHZ",
            UTCDateTime("2014-04-01T23:50:30.971"),
            UTCDateTime("2014-04-02T00:05:26.550"),
        ),   # whole event
        "P": {
            "arrival": {"OTAV": UTCDateTime("2014-04-01T23:51:30.971")},   # theoretical (TauP, iasp91)
            "travel_time_s": 283.97,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0273,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "OTAV", "00", "BHZ",
                UTCDateTime("2014-04-01T23:51:20.971"),
                UTCDateTime("2014-04-01T23:52:30.971"),
            ),
        },
        "S": {
            "arrival": {"OTAV": UTCDateTime("2014-04-01T23:55:26.550")},   # theoretical (TauP, iasp91)
            "travel_time_s": 519.55,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0182,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "OTAV", "00", "BHZ",
                UTCDateTime("2014-04-01T23:55:21.550"),
                UTCDateTime("2014-04-01T23:56:56.550"),
            ),
        },
        "sp_delay_s": 235.58,
    },

    # ----------------------------------------------------------------------
    # Kaikoura, New Zealand  |  Mw 7.8  |  IU.CTAO at 31.92 deg
    # ----------------------------------------------------------------------
    "Kaikoura_20161113": {
        "general": {
            "region": "Kaikoura, New Zealand",
            "origin": UTCDateTime("2016-11-13T11:02:56.000"),
            "latitude": -42.737,
            "longitude": 173.054,
            "depth_km": 15.0,
            "magnitude": 7.8,
        },
        "station": {
            "code": "IU.CTAO",
            "latitude": -20.088,
            "longitude": 146.254,
            "distance_deg": 31.92,
        },
        "make": (
            "IU", "CTAO", "00", "BHZ",
            UTCDateTime("2016-11-13T11:08:20.885"),
            UTCDateTime("2016-11-13T11:24:32.322"),
        ),   # whole event
        "P": {
            "arrival": {"CTAO": UTCDateTime("2016-11-13T11:09:20.885")},   # theoretical (TauP, iasp91)
            "travel_time_s": 384.89,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0433,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "CTAO", "00", "BHZ",
                UTCDateTime("2016-11-13T11:09:10.885"),
                UTCDateTime("2016-11-13T11:10:20.885"),
            ),
        },
        "S": {
            "arrival": {"CTAO": UTCDateTime("2016-11-13T11:14:32.322")},   # theoretical (TauP, iasp91)
            "travel_time_s": 696.32,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0288,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "CTAO", "00", "BHZ",
                UTCDateTime("2016-11-13T11:14:27.322"),
                UTCDateTime("2016-11-13T11:16:02.322"),
            ),
        },
        "sp_delay_s": 311.44,
    },

    # ----------------------------------------------------------------------
    # Gorkha, Nepal  |  Mw 7.8  |  IU.ULN at 26.16 deg
    # ----------------------------------------------------------------------
    "Gorkha_20150425": {
        "general": {
            "region": "Gorkha, Nepal",
            "origin": UTCDateTime("2015-04-25T06:11:25.000"),
            "latitude": 28.231,
            "longitude": 84.731,
            "depth_km": 8.0,
            "magnitude": 7.8,
        },
        "station": {
            "code": "IU.ULN",
            "latitude": 47.865,
            "longitude": 107.053,
            "distance_deg": 26.16,
        },
        "make": (
            "IU", "ULN", "00", "BHZ",
            UTCDateTime("2015-04-25T06:15:59.731"),
            UTCDateTime("2015-04-25T06:31:32.762"),
        ),   # whole event
        "P": {
            "arrival": {"ULN": UTCDateTime("2015-04-25T06:16:59.731")},   # theoretical (TauP, iasp91)
            "travel_time_s": 334.73,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0433,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "ULN", "00", "BHZ",
                UTCDateTime("2015-04-25T06:16:49.731"),
                UTCDateTime("2015-04-25T06:17:59.731"),
            ),
        },
        "S": {
            "arrival": {"ULN": UTCDateTime("2015-04-25T06:21:32.762")},   # theoretical (TauP, iasp91)
            "travel_time_s": 607.76,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0288,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "ULN", "00", "BHZ",
                UTCDateTime("2015-04-25T06:21:27.762"),
                UTCDateTime("2015-04-25T06:23:02.762"),
            ),
        },
        "sp_delay_s": 273.03,
    },

    # ----------------------------------------------------------------------
    # Haiti  |  Mw 7.0  |  IU.HKT at 24.07 deg
    # ----------------------------------------------------------------------
    "Haiti_20100112": {
        "general": {
            "region": "Haiti",
            "origin": UTCDateTime("2010-01-12T21:53:10.000"),
            "latitude": 18.443,
            "longitude": -72.571,
            "depth_km": 13.0,
            "magnitude": 7.0,
        },
        "station": {
            "code": "IU.HKT",
            "latitude": 29.962,
            "longitude": -95.838,
            "distance_deg": 24.07,
        },
        "make": (
            "IU", "HKT", "00", "BHZ",
            UTCDateTime("2010-01-12T21:57:25.005"),
            UTCDateTime("2010-01-12T22:12:43.224"),
        ),   # whole event
        "P": {
            "arrival": {"HKT": UTCDateTime("2010-01-12T21:58:25.005")},   # theoretical (TauP, iasp91)
            "travel_time_s": 315.01,
            "frequency": {
                "min_hz": 0.0109,
                "max_hz": 1.087,
                "dominant_hz": 0.1087,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "HKT", "00", "BHZ",
                UTCDateTime("2010-01-12T21:58:15.005"),
                UTCDateTime("2010-01-12T21:59:25.005"),
            ),
        },
        "S": {
            "arrival": {"HKT": UTCDateTime("2010-01-12T22:02:43.224")},   # theoretical (TauP, iasp91)
            "travel_time_s": 573.22,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0724,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "HKT", "00", "BHZ",
                UTCDateTime("2010-01-12T22:02:38.224"),
                UTCDateTime("2010-01-12T22:04:13.224"),
            ),
        },
        "sp_delay_s": 258.22,
    },

    # ----------------------------------------------------------------------
    # Kahramanmaras, Turkey  |  Mw 7.8  |  IU.KONO at 28.45 deg
    # ----------------------------------------------------------------------
    "Kahramanmaras_20230206": {
        "general": {
            "region": "Kahramanmaras, Turkey",
            "origin": UTCDateTime("2023-02-06T01:17:35.000"),
            "latitude": 37.226,
            "longitude": 37.014,
            "depth_km": 10.0,
            "magnitude": 7.8,
        },
        "station": {
            "code": "IU.KONO",
            "latitude": 59.649,
            "longitude": 9.598,
            "distance_deg": 28.45,
        },
        "make": (
            "IU", "KONO", "00", "BHZ",
            UTCDateTime("2023-02-06T01:22:30.020"),
            UTCDateTime("2023-02-06T01:38:18.366"),
        ),   # whole event
        "P": {
            "arrival": {"KONO": UTCDateTime("2023-02-06T01:23:30.020")},   # theoretical (TauP, iasp91)
            "travel_time_s": 355.02,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0433,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "KONO", "00", "BHZ",
                UTCDateTime("2023-02-06T01:23:20.020"),
                UTCDateTime("2023-02-06T01:24:30.020"),
            ),
        },
        "S": {
            "arrival": {"KONO": UTCDateTime("2023-02-06T01:28:18.366")},   # theoretical (TauP, iasp91)
            "travel_time_s": 643.37,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0288,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "KONO", "00", "BHZ",
                UTCDateTime("2023-02-06T01:28:13.366"),
                UTCDateTime("2023-02-06T01:29:48.366"),
            ),
        },
        "sp_delay_s": 288.35,
    },

    # ----------------------------------------------------------------------
    # Ridgecrest, California  |  Mw 7.1  |  IU.RSSD at 13.31 deg
    # ----------------------------------------------------------------------
    "Ridgecrest_20190706": {
        "general": {
            "region": "Ridgecrest, California",
            "origin": UTCDateTime("2019-07-06T03:19:53.000"),
            "latitude": 35.77,
            "longitude": -117.599,
            "depth_km": 8.0,
            "magnitude": 7.1,
        },
        "station": {
            "code": "IU.RSSD",
            "latitude": 44.121,
            "longitude": -104.036,
            "distance_deg": 13.31,
        },
        "make": (
            "IU", "RSSD", "00", "BHZ",
            UTCDateTime("2019-07-06T03:22:02.155"),
            UTCDateTime("2019-07-06T03:35:31.464"),
        ),   # whole event
        "P": {
            "arrival": {"RSSD": UTCDateTime("2019-07-06T03:23:02.155")},   # theoretical (TauP, iasp91)
            "travel_time_s": 189.16,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0968,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "RSSD", "00", "BHZ",
                UTCDateTime("2019-07-06T03:22:52.155"),
                UTCDateTime("2019-07-06T03:24:02.155"),
            ),
        },
        "S": {
            "arrival": {"RSSD": UTCDateTime("2019-07-06T03:25:31.464")},   # theoretical (TauP, iasp91)
            "travel_time_s": 338.46,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0646,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "RSSD", "00", "BHZ",
                UTCDateTime("2019-07-06T03:25:26.464"),
                UTCDateTime("2019-07-06T03:27:01.464"),
            ),
        },
        "sp_delay_s": 149.31,
    },

    # ----------------------------------------------------------------------
    # Wenchuan, China  |  Mw 7.9  |  IU.ULN at 17.1 deg
    # ----------------------------------------------------------------------
    "Wenchuan_20080512": {
        "general": {
            "region": "Wenchuan, China",
            "origin": UTCDateTime("2008-05-12T06:28:01.000"),
            "latitude": 31.002,
            "longitude": 103.322,
            "depth_km": 19.0,
            "magnitude": 7.9,
        },
        "station": {
            "code": "IU.ULN",
            "latitude": 47.865,
            "longitude": 107.053,
            "distance_deg": 17.1,
        },
        "make": (
            "IU", "ULN", "00", "BHZ",
            UTCDateTime("2008-05-12T06:30:58.925"),
            UTCDateTime("2008-05-12T06:45:09.483"),
        ),   # whole event
        "P": {
            "arrival": {"ULN": UTCDateTime("2008-05-12T06:31:58.925")},   # theoretical (TauP, iasp91)
            "travel_time_s": 237.93,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0386,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "ULN", "00", "BHZ",
                UTCDateTime("2008-05-12T06:31:48.925"),
                UTCDateTime("2008-05-12T06:32:58.925"),
            ),
        },
        "S": {
            "arrival": {"ULN": UTCDateTime("2008-05-12T06:35:09.483")},   # theoretical (TauP, iasp91)
            "travel_time_s": 428.48,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0257,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "ULN", "00", "BHZ",
                UTCDateTime("2008-05-12T06:35:04.483"),
                UTCDateTime("2008-05-12T06:36:39.483"),
            ),
        },
        "sp_delay_s": 190.56,
    },

    # ----------------------------------------------------------------------
    # Alaska Peninsula  |  Mw 8.2  |  IU.KIP at 33.94 deg
    # ----------------------------------------------------------------------
    "AlaskaPen_20210729": {
        "general": {
            "region": "Alaska Peninsula",
            "origin": UTCDateTime("2021-07-29T06:15:49.000"),
            "latitude": 55.364,
            "longitude": -157.888,
            "depth_km": 35.0,
            "magnitude": 8.2,
        },
        "station": {
            "code": "IU.KIP",
            "latitude": 21.423,
            "longitude": -158.015,
            "distance_deg": 33.94,
        },
        "make": (
            "IU", "KIP", "00", "BHZ",
            UTCDateTime("2021-07-29T06:21:28.757"),
            UTCDateTime("2021-07-29T06:37:51.936"),
        ),   # whole event
        "P": {
            "arrival": {"KIP": UTCDateTime("2021-07-29T06:22:28.757")},   # theoretical (TauP, iasp91)
            "travel_time_s": 399.76,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0273,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "KIP", "00", "BHZ",
                UTCDateTime("2021-07-29T06:22:18.757"),
                UTCDateTime("2021-07-29T06:23:28.757"),
            ),
        },
        "S": {
            "arrival": {"KIP": UTCDateTime("2021-07-29T06:27:51.936")},   # theoretical (TauP, iasp91)
            "travel_time_s": 722.94,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0182,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "KIP", "00", "BHZ",
                UTCDateTime("2021-07-29T06:27:46.936"),
                UTCDateTime("2021-07-29T06:29:21.936"),
            ),
        },
        "sp_delay_s": 323.18,
    },

    # ----------------------------------------------------------------------
    # Chiapas, Mexico  |  Mw 8.2  |  IU.SJG at 26.75 deg
    # ----------------------------------------------------------------------
    "Chiapas_20170908": {
        "general": {
            "region": "Chiapas, Mexico",
            "origin": UTCDateTime("2017-09-08T04:49:19.000"),
            "latitude": 15.022,
            "longitude": -93.899,
            "depth_km": 47.0,
            "magnitude": 8.2,
        },
        "station": {
            "code": "IU.SJG",
            "latitude": 18.109,
            "longitude": -66.15,
            "distance_deg": 26.75,
        },
        "make": (
            "IU", "SJG", "00", "BHZ",
            UTCDateTime("2017-09-08T04:53:54.148"),
            UTCDateTime("2017-09-08T05:09:27.481"),
        ),   # whole event
        "P": {
            "arrival": {"SJG": UTCDateTime("2017-09-08T04:54:54.148")},   # theoretical (TauP, iasp91)
            "travel_time_s": 335.15,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0273,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "SJG", "00", "BHZ",
                UTCDateTime("2017-09-08T04:54:44.148"),
                UTCDateTime("2017-09-08T04:55:54.148"),
            ),
        },
        "S": {
            "arrival": {"SJG": UTCDateTime("2017-09-08T04:59:27.481")},   # theoretical (TauP, iasp91)
            "travel_time_s": 608.48,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0182,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "SJG", "00", "BHZ",
                UTCDateTime("2017-09-08T04:59:22.481"),
                UTCDateTime("2017-09-08T05:00:57.481"),
            ),
        },
        "sp_delay_s": 273.33,
    },

    # ----------------------------------------------------------------------
    # Ecuador  |  Mw 7.8  |  IU.LVC at 25.37 deg
    # ----------------------------------------------------------------------
    "Ecuador_20160416": {
        "general": {
            "region": "Ecuador",
            "origin": UTCDateTime("2016-04-16T23:58:36.000"),
            "latitude": 0.382,
            "longitude": -79.922,
            "depth_km": 21.0,
            "magnitude": 7.8,
        },
        "station": {
            "code": "IU.LVC",
            "latitude": -22.613,
            "longitude": -68.911,
            "distance_deg": 25.37,
        },
        "make": (
            "IU", "LVC", "00", "BHZ",
            UTCDateTime("2016-04-17T00:03:01.636"),
            UTCDateTime("2016-04-17T00:18:27.955"),
        ),   # whole event
        "P": {
            "arrival": {"LVC": UTCDateTime("2016-04-17T00:04:01.636")},   # theoretical (TauP, iasp91)
            "travel_time_s": 325.64,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0433,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "LVC", "00", "BHZ",
                UTCDateTime("2016-04-17T00:03:51.636"),
                UTCDateTime("2016-04-17T00:05:01.636"),
            ),
        },
        "S": {
            "arrival": {"LVC": UTCDateTime("2016-04-17T00:08:27.955")},   # theoretical (TauP, iasp91)
            "travel_time_s": 591.96,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0288,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "LVC", "00", "BHZ",
                UTCDateTime("2016-04-17T00:08:22.955"),
                UTCDateTime("2016-04-17T00:09:57.955"),
            ),
        },
        "sp_delay_s": 266.32,
    },

    # ----------------------------------------------------------------------
    # Samoa  |  Mw 8.1  |  IU.HNR at 27.93 deg
    # ----------------------------------------------------------------------
    "Samoa_20090929": {
        "general": {
            "region": "Samoa",
            "origin": UTCDateTime("2009-09-29T17:48:10.000"),
            "latitude": -15.489,
            "longitude": -172.095,
            "depth_km": 18.0,
            "magnitude": 8.1,
        },
        "station": {
            "code": "IU.HNR",
            "latitude": -9.439,
            "longitude": 159.948,
            "distance_deg": 27.93,
        },
        "make": (
            "IU", "HNR", "00", "BHZ",
            UTCDateTime("2009-09-29T17:52:59.160"),
            UTCDateTime("2009-09-29T18:08:43.093"),
        ),   # whole event
        "P": {
            "arrival": {"HNR": UTCDateTime("2009-09-29T17:53:59.160")},   # theoretical (TauP, iasp91)
            "travel_time_s": 349.16,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0306,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "HNR", "00", "BHZ",
                UTCDateTime("2009-09-29T17:53:49.160"),
                UTCDateTime("2009-09-29T17:54:59.160"),
            ),
        },
        "S": {
            "arrival": {"HNR": UTCDateTime("2009-09-29T17:58:43.093")},   # theoretical (TauP, iasp91)
            "travel_time_s": 633.09,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0204,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "HNR", "00", "BHZ",
                UTCDateTime("2009-09-29T17:58:38.093"),
                UTCDateTime("2009-09-29T18:00:13.093"),
            ),
        },
        "sp_delay_s": 283.93,
    },

    # ----------------------------------------------------------------------
    # Sea of Okhotsk (dyb)  |  Mw 8.3  |  IU.ULN at 29.13 deg
    # ----------------------------------------------------------------------
    "Okhotsk_20130524": {
        "general": {
            "region": "Sea of Okhotsk (dyb)",
            "origin": UTCDateTime("2013-05-24T05:44:49.000"),
            "latitude": 54.874,
            "longitude": 153.281,
            "depth_km": 598.0,
            "magnitude": 8.3,
        },
        "station": {
            "code": "IU.ULN",
            "latitude": 47.865,
            "longitude": 107.053,
            "distance_deg": 29.13,
        },
        "make": (
            "IU", "ULN", "00", "BHZ",
            UTCDateTime("2013-05-24T05:49:03.110"),
            UTCDateTime("2013-05-24T06:04:14.907"),
        ),   # whole event
        "P": {
            "arrival": {"ULN": UTCDateTime("2013-05-24T05:50:03.110")},   # theoretical (TauP, iasp91)
            "travel_time_s": 314.11,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0243,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "ULN", "00", "BHZ",
                UTCDateTime("2013-05-24T05:49:53.110"),
                UTCDateTime("2013-05-24T05:51:03.110"),
            ),
        },
        "S": {
            "arrival": {"ULN": UTCDateTime("2013-05-24T05:54:14.907")},   # theoretical (TauP, iasp91)
            "travel_time_s": 565.91,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0162,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "ULN", "00", "BHZ",
                UTCDateTime("2013-05-24T05:54:09.907"),
                UTCDateTime("2013-05-24T05:55:44.907"),
            ),
        },
        "sp_delay_s": 251.8,
    },

    # ----------------------------------------------------------------------
    # Fiji (dyb)  |  Mw 7.9  |  IU.MIDW at 46.34 deg
    # ----------------------------------------------------------------------
    "Fiji_20180906": {
        "general": {
            "region": "Fiji (dyb)",
            "origin": UTCDateTime("2018-09-06T15:49:18.000"),
            "latitude": -18.113,
            "longitude": -178.153,
            "depth_km": 600.0,
            "magnitude": 7.9,
        },
        "station": {
            "code": "IU.MIDW",
            "latitude": 28.216,
            "longitude": -177.37,
            "distance_deg": 46.34,
        },
        "make": (
            "IU", "MIDW", "00", "BHZ",
            UTCDateTime("2018-09-06T15:55:51.251"),
            UTCDateTime("2018-09-06T16:12:56.090"),
        ),   # whole event
        "P": {
            "arrival": {"MIDW": UTCDateTime("2018-09-06T15:56:51.251")},   # theoretical (TauP, iasp91)
            "travel_time_s": 453.25,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0386,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "MIDW", "00", "BHZ",
                UTCDateTime("2018-09-06T15:56:41.251"),
                UTCDateTime("2018-09-06T15:57:51.251"),
            ),
        },
        "S": {
            "arrival": {"MIDW": UTCDateTime("2018-09-06T16:02:56.090")},   # theoretical (TauP, iasp91)
            "travel_time_s": 818.09,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0257,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "MIDW", "00", "BHZ",
                UTCDateTime("2018-09-06T16:02:51.090"),
                UTCDateTime("2018-09-06T16:04:26.090"),
            ),
        },
        "sp_delay_s": 364.84,
    },

    # ----------------------------------------------------------------------
    # Noto, Japan  |  Mw 7.5  |  IU.TATO at 18.35 deg
    # ----------------------------------------------------------------------
    "Noto_20240101": {
        "general": {
            "region": "Noto, Japan",
            "origin": UTCDateTime("2024-01-01T07:10:09.000"),
            "latitude": 37.486,
            "longitude": 137.271,
            "depth_km": 10.0,
            "magnitude": 7.5,
        },
        "station": {
            "code": "IU.TATO",
            "latitude": 24.974,
            "longitude": 121.497,
            "distance_deg": 18.35,
        },
        "make": (
            "IU", "TATO", "00", "BHZ",
            UTCDateTime("2024-01-01T07:13:23.521"),
            UTCDateTime("2024-01-01T07:27:49.442"),
        ),   # whole event
        "P": {
            "arrival": {"TATO": UTCDateTime("2024-01-01T07:14:23.521")},   # theoretical (TauP, iasp91)
            "travel_time_s": 254.52,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0611,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "TATO", "00", "BHZ",
                UTCDateTime("2024-01-01T07:14:13.521"),
                UTCDateTime("2024-01-01T07:15:23.521"),
            ),
        },
        "S": {
            "arrival": {"TATO": UTCDateTime("2024-01-01T07:17:49.442")},   # theoretical (TauP, iasp91)
            "travel_time_s": 460.44,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0407,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "TATO", "00", "BHZ",
                UTCDateTime("2024-01-01T07:17:44.442"),
                UTCDateTime("2024-01-01T07:19:19.442"),
            ),
        },
        "sp_delay_s": 205.92,
    },

    # ----------------------------------------------------------------------
    # Al Haouz, Morocco  |  Mw 6.8  |  IU.ANTO at 34.35 deg
    # ----------------------------------------------------------------------
    "Morocco_20230908": {
        "general": {
            "region": "Al Haouz, Morocco",
            "origin": UTCDateTime("2023-09-08T22:11:01.000"),
            "latitude": 31.055,
            "longitude": -8.386,
            "depth_km": 19.0,
            "magnitude": 6.8,
        },
        "station": {
            "code": "IU.ANTO",
            "latitude": 39.868,
            "longitude": 32.793,
            "distance_deg": 34.35,
        },
        "make": (
            "IU", "ANTO", "00", "BHZ",
            UTCDateTime("2023-09-08T22:16:46.477"),
            UTCDateTime("2023-09-08T22:33:13.986"),
        ),   # whole event
        "P": {
            "arrival": {"ANTO": UTCDateTime("2023-09-08T22:17:46.477")},   # theoretical (TauP, iasp91)
            "travel_time_s": 405.48,
            "frequency": {
                "min_hz": 0.0137,
                "max_hz": 1.368,
                "dominant_hz": 0.1368,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "ANTO", "00", "BHZ",
                UTCDateTime("2023-09-08T22:17:36.477"),
                UTCDateTime("2023-09-08T22:18:46.477"),
            ),
        },
        "S": {
            "arrival": {"ANTO": UTCDateTime("2023-09-08T22:23:13.986")},   # theoretical (TauP, iasp91)
            "travel_time_s": 732.99,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0912,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "ANTO", "00", "BHZ",
                UTCDateTime("2023-09-08T22:23:08.986"),
                UTCDateTime("2023-09-08T22:24:43.986"),
            ),
        },
        "sp_delay_s": 327.51,
    },

    # ----------------------------------------------------------------------
    # L'Aquila, Italy  |  Mw 6.3  |  IU.KBS at 36.59 deg
    # ----------------------------------------------------------------------
    "LAquila_20090406": {
        "general": {
            "region": "L'Aquila, Italy",
            "origin": UTCDateTime("2009-04-06T01:32:39.000"),
            "latitude": 42.334,
            "longitude": 13.334,
            "depth_km": 9.0,
            "magnitude": 6.3,
        },
        "station": {
            "code": "IU.KBS",
            "latitude": 78.915,
            "longitude": 11.938,
            "distance_deg": 36.59,
        },
        "make": (
            "IU", "KBS", "00", "BHZ",
            UTCDateTime("2009-04-06T01:38:45.166"),
            UTCDateTime("2009-04-06T01:55:28.814"),
        ),   # whole event
        "P": {
            "arrival": {"KBS": UTCDateTime("2009-04-06T01:39:45.166")},   # theoretical (TauP, iasp91)
            "travel_time_s": 426.17,
            "frequency": {
                "min_hz": 0.0243,
                "max_hz": 2.433,
                "dominant_hz": 0.2433,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "KBS", "00", "BHZ",
                UTCDateTime("2009-04-06T01:39:35.166"),
                UTCDateTime("2009-04-06T01:40:45.166"),
            ),
        },
        "S": {
            "arrival": {"KBS": UTCDateTime("2009-04-06T01:45:28.814")},   # theoretical (TauP, iasp91)
            "travel_time_s": 769.81,
            "frequency": {
                "min_hz": 0.0162,
                "max_hz": 1.622,
                "dominant_hz": 0.1622,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "KBS", "00", "BHZ",
                UTCDateTime("2009-04-06T01:45:23.814"),
                UTCDateTime("2009-04-06T01:46:58.814"),
            ),
        },
        "sp_delay_s": 343.65,
    },

    # ----------------------------------------------------------------------
    # Christchurch, NZ  |  Mw 6.2  |  IU.NWAO at 43.97 deg
    # ----------------------------------------------------------------------
    "Christchurch_20110222": {
        "general": {
            "region": "Christchurch, NZ",
            "origin": UTCDateTime("2011-02-22T23:51:42.000"),
            "latitude": -43.583,
            "longitude": 172.68,
            "depth_km": 5.0,
            "magnitude": 6.2,
        },
        "station": {
            "code": "IU.NWAO",
            "latitude": -32.928,
            "longitude": 117.239,
            "distance_deg": 43.97,
        },
        "make": (
            "IU", "NWAO", "00", "BHZ",
            UTCDateTime("2011-02-22T23:58:49.986"),
            UTCDateTime("2011-02-23T00:16:23.166"),
        ),   # whole event
        "P": {
            "arrival": {"NWAO": UTCDateTime("2011-02-22T23:59:49.986")},   # theoretical (TauP, iasp91)
            "travel_time_s": 487.99,
            "frequency": {
                "min_hz": 0.0273,
                "max_hz": 2.729,
                "dominant_hz": 0.2729,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "NWAO", "00", "BHZ",
                UTCDateTime("2011-02-22T23:59:39.986"),
                UTCDateTime("2011-02-23T00:00:49.986"),
            ),
        },
        "S": {
            "arrival": {"NWAO": UTCDateTime("2011-02-23T00:06:23.166")},   # theoretical (TauP, iasp91)
            "travel_time_s": 881.17,
            "frequency": {
                "min_hz": 0.0182,
                "max_hz": 1.82,
                "dominant_hz": 0.182,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "NWAO", "00", "BHZ",
                UTCDateTime("2011-02-23T00:06:18.166"),
                UTCDateTime("2011-02-23T00:07:53.166"),
            ),
        },
        "sp_delay_s": 393.18,
    },

    # ----------------------------------------------------------------------
    # Denali, Alaska  |  Mw 7.9  |  IU.ANMO at 37.94 deg
    # ----------------------------------------------------------------------
    "Denali_20021103": {
        "general": {
            "region": "Denali, Alaska",
            "origin": UTCDateTime("2002-11-03T22:12:41.000"),
            "latitude": 63.517,
            "longitude": -147.444,
            "depth_km": 4.0,
            "magnitude": 7.9,
        },
        "station": {
            "code": "IU.ANMO",
            "latitude": 34.946,
            "longitude": -106.457,
            "distance_deg": 37.94,
        },
        "make": (
            "IU", "ANMO", "00", "BHZ",
            UTCDateTime("2002-11-03T22:18:59.456"),
            UTCDateTime("2002-11-03T22:35:52.771"),
        ),   # whole event
        "P": {
            "arrival": {"ANMO": UTCDateTime("2002-11-03T22:19:59.456")},   # theoretical (TauP, iasp91)
            "travel_time_s": 438.46,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0386,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "ANMO", "00", "BHZ",
                UTCDateTime("2002-11-03T22:19:49.456"),
                UTCDateTime("2002-11-03T22:20:59.456"),
            ),
        },
        "S": {
            "arrival": {"ANMO": UTCDateTime("2002-11-03T22:25:52.771")},   # theoretical (TauP, iasp91)
            "travel_time_s": 791.77,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0257,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "ANMO", "00", "BHZ",
                UTCDateTime("2002-11-03T22:25:47.771"),
                UTCDateTime("2002-11-03T22:27:22.771"),
            ),
        },
        "sp_delay_s": 353.32,
    },

    # ----------------------------------------------------------------------
    # Peru (mellemdyb)  |  Mw 8.0  |  IU.TRQA at 34.43 deg
    # ----------------------------------------------------------------------
    "Peru_20190526": {
        "general": {
            "region": "Peru (mellemdyb)",
            "origin": UTCDateTime("2019-05-26T07:41:15.000"),
            "latitude": -5.812,
            "longitude": -75.27,
            "depth_km": 123.0,
            "magnitude": 8.0,
        },
        "station": {
            "code": "IU.TRQA",
            "latitude": -38.057,
            "longitude": -61.979,
            "distance_deg": 34.43,
        },
        "make": (
            "IU", "TRQA", "00", "BHZ",
            UTCDateTime("2019-05-26T07:46:50.528"),
            UTCDateTime("2019-05-26T08:03:10.245"),
        ),   # whole event
        "P": {
            "arrival": {"TRQA": UTCDateTime("2019-05-26T07:47:50.528")},   # theoretical (TauP, iasp91)
            "travel_time_s": 395.53,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0344,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "TRQA", "00", "BHZ",
                UTCDateTime("2019-05-26T07:47:40.528"),
                UTCDateTime("2019-05-26T07:48:50.528"),
            ),
        },
        "S": {
            "arrival": {"TRQA": UTCDateTime("2019-05-26T07:53:10.245")},   # theoretical (TauP, iasp91)
            "travel_time_s": 715.25,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0229,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "TRQA", "00", "BHZ",
                UTCDateTime("2019-05-26T07:53:05.245"),
                UTCDateTime("2019-05-26T07:54:40.245"),
            ),
        },
        "sp_delay_s": 319.72,
    },

    # ----------------------------------------------------------------------
    # Solomon Islands  |  Mw 8.1  |  IU.GUMO at 25.15 deg
    # ----------------------------------------------------------------------
    "Solomon_20070401": {
        "general": {
            "region": "Solomon Islands",
            "origin": UTCDateTime("2007-04-01T20:39:56.000"),
            "latitude": -8.466,
            "longitude": 157.043,
            "depth_km": 24.0,
            "magnitude": 8.1,
        },
        "station": {
            "code": "IU.GUMO",
            "latitude": 13.589,
            "longitude": 144.868,
            "distance_deg": 25.15,
        },
        "make": (
            "IU", "GUMO", "00", "BHZ",
            UTCDateTime("2007-04-01T20:44:19.227"),
            UTCDateTime("2007-04-01T20:59:43.753"),
        ),   # whole event
        "P": {
            "arrival": {"GUMO": UTCDateTime("2007-04-01T20:45:19.227")},   # theoretical (TauP, iasp91)
            "travel_time_s": 323.23,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0306,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "GUMO", "00", "BHZ",
                UTCDateTime("2007-04-01T20:45:09.227"),
                UTCDateTime("2007-04-01T20:46:19.227"),
            ),
        },
        "S": {
            "arrival": {"GUMO": UTCDateTime("2007-04-01T20:49:43.753")},   # theoretical (TauP, iasp91)
            "travel_time_s": 587.75,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0204,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "GUMO", "00", "BHZ",
                UTCDateTime("2007-04-01T20:49:38.753"),
                UTCDateTime("2007-04-01T20:51:13.753"),
            ),
        },
        "sp_delay_s": 264.53,
    },

    # ----------------------------------------------------------------------
    # Haida Gwaii, Canada  |  Mw 7.8  |  IU.TUC at 25.6 deg
    # ----------------------------------------------------------------------
    "HaidaGwaii_20121028": {
        "general": {
            "region": "Haida Gwaii, Canada",
            "origin": UTCDateTime("2012-10-28T03:04:08.000"),
            "latitude": 52.788,
            "longitude": -132.101,
            "depth_km": 14.0,
            "magnitude": 7.8,
        },
        "station": {
            "code": "IU.TUC",
            "latitude": 32.31,
            "longitude": -110.785,
            "distance_deg": 25.6,
        },
        "make": (
            "IU", "TUC", "00", "BHZ",
            UTCDateTime("2012-10-28T03:08:36.737"),
            UTCDateTime("2012-10-28T03:24:05.341"),
        ),   # whole event
        "P": {
            "arrival": {"TUC": UTCDateTime("2012-10-28T03:09:36.737")},   # theoretical (TauP, iasp91)
            "travel_time_s": 328.74,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0433,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "TUC", "00", "BHZ",
                UTCDateTime("2012-10-28T03:09:26.737"),
                UTCDateTime("2012-10-28T03:10:36.737"),
            ),
        },
        "S": {
            "arrival": {"TUC": UTCDateTime("2012-10-28T03:14:05.341")},   # theoretical (TauP, iasp91)
            "travel_time_s": 597.34,
            "frequency": {
                "min_hz": 0.01,
                "max_hz": 1.0,
                "dominant_hz": 0.0288,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "TUC", "00", "BHZ",
                UTCDateTime("2012-10-28T03:14:00.341"),
                UTCDateTime("2012-10-28T03:15:35.341"),
            ),
        },
        "sp_delay_s": 268.6,
    },

    # ----------------------------------------------------------------------
    # Nabro, Eritrea  |  Mw None  |  IU.FURI at 5.29 deg
    # ----------------------------------------------------------------------
    "Nabro_20110830": {
        "general": {
            "region": "Nabro, Eritrea",
            "origin": UTCDateTime("2011-08-30T16:57:05.000"),
            "latitude": 13.2888,
            "longitude": 41.6744,
            "depth_km": 3.4,
            "magnitude": None,
        },
        "station": {
            "code": "IU.FURI",
            "latitude": 8.895,
            "longitude": 38.68,
            "distance_deg": 5.29,
        },
        "make": (
            "IU", "FURI", "00", "BHZ",
            UTCDateTime("2011-08-30T16:57:24.786"),
            UTCDateTime("2011-08-30T17:09:27.277"),
        ),   # whole event
        "P": {
            "arrival": {"FURI": UTCDateTime("2011-08-30T16:58:24.786")},   # theoretical (TauP, iasp91)
            "travel_time_s": 79.79,
            "frequency": {
                "min_hz": 0.1932,
                "max_hz": 19.322,
                "dominant_hz": 1.9322,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 70.0,
            "make": (
                "IU", "FURI", "00", "BHZ",
                UTCDateTime("2011-08-30T16:58:14.786"),
                UTCDateTime("2011-08-30T16:59:24.786"),
            ),
        },
        "S": {
            "arrival": {"FURI": UTCDateTime("2011-08-30T16:59:27.277")},   # theoretical (TauP, iasp91)
            "travel_time_s": 142.28,
            "frequency": {
                "min_hz": 0.1288,
                "max_hz": 12.882,
                "dominant_hz": 1.2882,
                "frequency_distribution": None,   # fill with measure()
                "source": "brune_estimate",
            },
            "amplitude": None,
            "duration_s": 95.0,
            "make": (
                "IU", "FURI", "00", "BHZ",
                UTCDateTime("2011-08-30T16:59:22.277"),
                UTCDateTime("2011-08-30T17:00:57.277"),
            ),
        },
        "sp_delay_s": 62.49,
    },
}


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
