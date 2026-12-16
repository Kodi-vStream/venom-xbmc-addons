# coding: utf-8
from resources.lib.handler.requestHandler import cRequestHandler
from resources.lib.parser import cParser
from resources.hosters.hoster import iHoster
from resources.lib.comaddon import VSlog

import re
from urllib.parse import urljoin

#From https://github.com/Gujal00/ResolveURL/blob/master/script.module.resolveurl/lib/resolveurl/plugins/voesx.py
UA = 'Mozilla/5.0 (Windows NT 6.1; Win64; x64; rv:66.0) Gecko/20100101 Firefox/66.0'
MAX_REDIRECTS = 5
VOE_LUT = "['@$','^^','~@','%?','*~','!!','#&']"

class cHoster(iHoster):

    def __init__(self):
        iHoster.__init__(self, 'voe', 'Voe')

    def __getHost(self, url):
        parts = url.split('//', 1)
        host = parts[0] + '//' + parts[1].split('/', 1)[0]
        return host

    def _getMediaLinkForGuest(self):
        api_call = ''
        oParser = cParser()

        url = self._url

        oRequest = cRequestHandler(url)
        oRequest.addHeaderEntry('User-Agent', UA)
        sHtmlContent = oRequest.request()

        # redirections de domaine par javascript (la page ne contient alors pas encore les donnees)
        sPattern = r"""window\.location\.(?:href\s*=\s*|replace\(\s*)['"]([^'"]+)"""
        for _ in range(MAX_REDIRECTS):
            if 'application/json' in sHtmlContent:
                break
            aResult = oParser.parse(sHtmlContent, sPattern)
            if not aResult[0]:
                break
            url = urljoin(url, aResult[1][0])
            oRequest = cRequestHandler(url)
            oRequest.addHeaderEntry('User-Agent', UA)
            sHtmlContent = oRequest.request()

        # format actuel : donnees chiffrees dans <script type="application/json">, motifs de remplissage fixes
        # (re direct : cParser.parse modifie certaines sequences du texte)
        m = re.search(r'<script type="application/json">\s*\["([^"]+)"\]\s*</script>', sHtmlContent)
        if m:
            try:
                s = voe_decode(m.group(1), VOE_LUT)
                file = s.get('file') or s.get('source') or s.get('direct_access_url')
                if file:
                    api_call = file + '|User-Agent=' + UA
            except Exception as e:
                VSlog('voe: format actuel illisible (%s)' % e)

        # miroirs qui ne sont pas du Voe (ex. voembed.net est un lecteur Vidmoly) : lien dans sources: [{ file: '...' }]
        if not api_call:
            m = re.search(r"sources:\s*\[\s*\{\s*file:\s*['\"]([^'\"]+\.(?:m3u8|mp4)[^'\"]*)", sHtmlContent)
            if m:
                api_call = m.group(1) + '|User-Agent=' + UA + '&Referer=' + self.__getHost(url) + '/'

        sPattern = 'json">\["([^"]+)"]</script>\s*<script\s*src="([^"]+)'
        aResult = oParser.parse(sHtmlContent, sPattern) if not api_call else (False, [])

        if aResult[0]:
            url2 = self.__getHost(url) + aResult[1][0][1]
            code = aResult[1][0][0]

            oRequest = cRequestHandler(url2)
            oRequest.addHeaderEntry('User-Agent', UA)
            sHtmlContent = oRequest.request()

            sPattern = "(\[(?:'\W{2}'[,\]]){1,9})"
            aResult = oParser.parse(sHtmlContent, sPattern)

            if aResult[0]:
                s = voe_decode(code, aResult[1][0])
                file = ''
                for i in s:
                    if i == 'file' or i == 'source':
                        file = s[i]
                        break
                if file:
                    api_call = file + '|User-Agent=' + UA # + '&Referer=' + url

        if api_call:
            return True, api_call

        return False, False



def voe_decode(ct, luts):
    import json, re, base64
    lut = [''.join([('\\' + x) if x in '.*+?^${}()|[]\\' else x for x in i]) for i in luts[2:-2].split("','")]
    txt = ''
    for i in ct:
        x = ord(i)
        if 64 < x < 91:
            x = (x - 52) % 26 + 65
        elif 96 < x < 123:
            x = (x - 84) % 26 + 97
        txt += chr(x)
    for i in lut:
        txt = re.sub(i, '', txt)
    ct = base64.b64decode(txt)
    txt = ''.join([chr(i - 3) for i in ct])
    txt = base64.b64decode(txt[::-1])
    return json.loads(txt)
