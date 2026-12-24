"""Where things are: this repository's art, and the checkout of Uplink that the results are written into.

That is the submodule uplink/, or the folder named in $UPLINK:

    UPLINK=~/code/Uplink python3 generators/app_icon.py
"""
import os

DESIGN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(DESIGN, 'art')
BUILD = os.path.join(DESIGN, 'build')
UPLINK = os.path.abspath(os.path.expanduser(os.environ.get('UPLINK') or os.path.join(DESIGN, 'uplink')))

if not os.path.exists(os.path.join(UPLINK, 'pubspec.yaml')):
    raise SystemExit(f'No Uplink in {UPLINK}: run git submodule update --init, or set UPLINK to a checkout of it')
