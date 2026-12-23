"""Guard first upload and compare public downloads against staging."""
import hashlib
import json
import os
from pathlib import Path
import sys
from urllib.error import HTTPError
from urllib.request import urlopen
from xml.etree import ElementTree as ET

host = 'https://jars.sogeo.services'
base = 'ch/so/agi/java-platform/'
release = '4.2.1-1'
action, target = sys.argv[1:]
if target not in ('snapshot','release'):
    sys.exit('Invalid target')
version = release + ('-SNAPSHOT' if target == 'snapshot' else '')
directory = f'{target}s/{base}{version}'
url = host+'/'+directory+'/'


def read(uri):
    with urlopen(uri,timeout=30) as response:
        if response.url != uri or response.status != 200:
            sys.exit('Ambiguous response '+uri)
        return response.read()


def absent(uri):
    try:
        read(uri)
    except HTTPError as e:
        if e.code == 404:
            return
        raise
    sys.exit('Existing publication: '+uri)


if action == 'preflight':
    for folder in {directory, 'releases/'+base+release}:
        absent(host+'/api/maven/details/'+folder)
    for ext in ('pom','module'):
        absent(host+'/releases/'+base+release+'/java-platform-'+release+'.'+ext)
    absent(url+'maven-metadata.xml')
    if target == 'release':
        read(host+'/snapshots/'+base+release+'-SNAPSHOT/maven-metadata.xml')
    sys.exit(0)

values = {'pom':version,'module':version}
if target == 'snapshot':
    xml = ET.fromstring(read(url+'maven-metadata.xml'))
    for ext in values:
        node, = [n for n in xml.findall('.//snapshotVersion') if n.findtext('extension') == ext]
        values[ext] = node.findtext('value')
    if len(set(values.values())) != 1:
        sys.exit('Mixed snapshot versions')
evidence = dict(gav='ch.so.agi:java-platform:'+version,commit=os.environ['GITHUB_SHA'],
                run='https://github.com/sogis/java-platform/actions/runs/'+os.environ['GITHUB_RUN_ID'],
                builder=os.environ['BUILDER'],gradle='9.9.4',consumers=['Maven','Gradle module','Gradle POM'])
for ext, filename in [('pom','pom-default.xml'),('module','module.json')]:
    uri = url+'java-platform-'+values[ext]+'.'+ext
    payload = read(uri)
    if payload != Path('build/publications/bom',filename).read_bytes():
        sys.exit('Remote mismatch '+uri)
    evidence[ext] = dict(url=uri,sha256=hashlib.sha256(payload).hexdigest())
Path('results/publication.json').write_text(json.dumps(evidence,indent=2))
