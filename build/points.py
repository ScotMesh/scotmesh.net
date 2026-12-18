"""Refresh points.json (both networks' node positions) and draw Shetland in its true place.

Run before build.py. MeshCore positions come from CoreScope, Meshtastic from the
Meshtastic site's feed; both are public. Positions use the same projection as the
coastline (coast.txt), with Shetland north-east of Orkney, not in an inset box.
"""
import json, pathlib, urllib.request, datetime

# The coastline's projection (equirectangular, longitude squeezed by cos(mean latitude)).
K, X0, SCALE, LA1 = 0.5444211908892563, -4.69155497254716, 139.42456897345883, 59.39278743335667
# Scotland, roughly, so neighbours' nodes stay off the map.
POLY = [[-4.4, 54.6], [-3.0, 54.95], [-2.0, 55.45], [-2.03, 55.8], [-1.5, 57.0], [-1.7, 57.7], [-2.0, 58.7], [-0.7, 60.95],
        [-2.6, 61.05], [-4.0, 59.5], [-6.0, 58.75], [-8.75, 58.1], [-7.8, 56.7], [-7.0, 56.0], [-6.6, 55.5], [-5.9, 55.15], [-5.0, 54.9]]
DAYS = 5


def project(lat, lon):
    return round((lon * K - X0) * SCALE, 1), round((LA1 - lat) * SCALE, 1)


def inside(lat, lon):
    ins, j = False, len(POLY) - 1
    for i, (xi, yi) in enumerate(POLY):
        xj, yj = POLY[j]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
            ins = not ins
        j = i
    return ins


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'scotmesh.net build'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    cut = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=DAYS)).isoformat()[:19]
    mc = []
    for n in get('https://corescope.scotmesh.net/api/nodes?limit=8000')['nodes']:
        lat, lon, role = n.get('lat'), n.get('lon'), n.get('role')
        if not lat or not lon or role not in ('repeater', 'companion', 'room') or (n.get('last_seen') or '')[:19] < cut:
            continue
        if inside(lat, lon):
            mc.append([*project(lat, lon), 'repeater' if role == 'room' else role])
    mt = []
    for n in get('https://meshtastic.scotmesh.net/api/summary')['nodes']:
        lat, lon = n.get('lat'), n.get('lon')
        if lat and lon and (n.get('last_heard') or '')[:19] >= cut and inside(lat, lon):
            mt.append([*project(lat, lon), n.get('role') or 'CLIENT'])
    old = json.loads(pathlib.Path('points.json').read_text())
    pathlib.Path('points.json').write_text(json.dumps({'mc': mc, 'mt': mt, 'rns': old.get('rns', [])}))
    print('points: %d MeshCore, %d Meshtastic (%d north of 59.5)' % (len(mc), len(mt), sum(1 for p in mc + mt if p[1] < (LA1 - 59.5) * SCALE)))


if __name__ == '__main__':
    main()
