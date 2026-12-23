import io
import runpy
from unittest.mock import patch
from urllib.error import HTTPError


def test(mode):
    def respond(uri, **kwargs):
        if mode == 'collision' and uri.endswith('java-platform/maven-metadata.xml'):
            response = io.BytesIO(b'<metadata><versioning><versions><version>4.2.1-1</version></versions></versioning></metadata>')
            response.status = 200
            response.url = uri
            return response
        raise HTTPError(uri if mode != 'redirect' else uri+'/other',404,'absent',{},io.BytesIO())

    with patch('urllib.request.urlopen',respond), patch('sys.argv',['remote.py','preflight','snapshot']):
        try:
            runpy.run_path('tests/remote.py')
        except SystemExit as error:
            assert (error.code == 0 and mode == 'empty') or (mode == 'collision' and 'already recorded' in str(error))
        except HTTPError:
            assert mode == 'redirect'
        else:
            raise AssertionError(mode)


for case in ('empty','collision','redirect'):
    test(case)
