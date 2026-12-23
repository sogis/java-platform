import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

version = sys.argv[1]
pub = Path('build/publications/bom')
pom = ET.parse(pub/'pom-default.xml')
for element in pom.iter():
    element.tag = element.tag.split('}')[-1]
assert [pom.findtext(k) for k in ('groupId','artifactId','version','packaging')] == [
    'ch.so.agi','java-platform',version,'pom']
assert pom.find('dependencies') is None
dep, = pom.findall('dependencyManagement/dependencies/dependency')
assert [dep.findtext(k) for k in ('groupId','artifactId','version','type','scope')] == [
    'org.springframework.boot','spring-boot-dependencies','4.2.1','pom','import']
mod = json.loads((pub/'module.json').read_text())
assert [mod['component'][k] for k in ('group','module','version')] == ['ch.so.agi','java-platform',version]
assert mod['createdBy']['gradle']['version'] == '9.9.4'
assert {v['name'] for v in mod['variants']} == {'apiElements','runtimeElements'}
for variant in mod['variants']:
    d, = variant['dependencies']
    assert (d['group'],d['module'],d['version']['requires']) == ('org.springframework.boot','spring-boot-dependencies','4.2.1')
    assert not variant.get('files') and not variant.get('dependencyConstraints')
for mode in ('maven','module','pom'):
    data = Path('results',mode+'.txt').read_text()
    for key, want in [('org.springframework.boot:spring-boot','4.2.1'),
                      ('org.apache.tomcat.embed:tomcat-embed-core','11.0.30')]:
        got = re.findall(re.escape(key)+r':(?:jar:)?([^:\s]+)',data)
        if got != [want]:
            sys.exit(f'{mode} {key}: expected {want}, got {got}')

def graph(name):
    return Path('results',name+'.txt').read_text()

maven = set(re.findall(r'([\w.-]+:[\w.-]+):jar:([^:]+):(?:compile|runtime)',graph('maven')))
for name in ('module','pom'):
    gradle = set(re.findall(r'^Resolved ([\w.-]+:[\w.-]+):([^\s]+)',graph(name),re.M))
    if not maven or gradle != maven:
        sys.exit(f'{name} differs from Maven: {gradle ^ maven}')
