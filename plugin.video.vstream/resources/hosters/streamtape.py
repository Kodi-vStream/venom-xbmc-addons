# -*- coding: utf-8 -*-
# vStream https://github.com/Kodi-vStream/venom-xbmc-addons
import re

from resources.lib.handler.requestHandler import cRequestHandler
from resources.lib.parser import cParser
from resources.hosters.hoster import iHoster

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36'


class cHoster(iHoster):
    def __init__(self):
        iHoster.__init__(self, 'streamtape', 'Streamtape')

    def _getMediaLinkForGuest(self):
        # Streamtape repond au hasard 404 ou 500 ("error on our side") : jusqu'a 3 essais
        self._url = self._url.replace('streamtape', 'tapepops')
        for _ in range(3):
            result = self._tryOnce()
            if result[0]:
                return result
        return False, False

    def _tryOnce(self):
        api_call = ''
        oParser = cParser()

        oRequest = cRequestHandler(self._url)
        oRequest.addHeaderEntry('User-Agent', UA)
        sHtmlContent = oRequest.request()
        cookie = oRequest.GetCookies()

        # La page contient plusieurs affectations du lien (ideoolink, robotlink...) dont certaines sont des leurres :
        # chacune assemble un prefixe et un texte coupe par .substring(n). Seule la bonne donne ".../get_video?...".
        link = findGetVideo(sHtmlContent, self._url.split('/')[2])
        if link:
            api_call = getLocation(link + "&stream=1", cookie)
            if api_call:
                return True, api_call + '|Referer=' + api_call

        sPattern1 = 'ById\(\'ideoo.+?=\s*["\']([^"\']+)[\'"].+?["\']([^"\']+)\'\)'
        aResult = oParser.parse(sHtmlContent, sPattern1)

        if aResult[0] is True:
            url = aResult[1][0][1]
            if '?' in url:
                api_call = 'https://tapepops.com/get_video' + url[url.find('?'):] + "&stream=1"
            else:
                api_call = 'https://tapepops.com/get_video?id=' + url + "&stream=1"

            api_call = getLocation(api_call, cookie)
            if api_call:
                return True, api_call + '|Referer=' + api_call

        return False, False
    
    
def getLocation(url, c):
    oRequestHandler = cRequestHandler(url)
    oRequestHandler.disableRedirect()
    oRequestHandler.addHeaderEntry('User-Agent', UA)
    oRequestHandler.addHeaderEntry('Cookie', c)
    oRequestHandler.request()
    
    response = oRequestHandler.getResponseHeader()
    if 'location' in response:
        return response['Location']
    return False



def findGetVideo(sHtml, host):
    """Assemble prefixe + ('texte').substring(a).substring(b) pour chaque affectation et garde celle qui vaut
    https://<le domaine de la page>/get_video?... (les leurres utilisent d'autres domaines ou d'autres noms)."""
    pattern = r"""ById\('\w+'\)\.innerHTML\s*=\s*(['"])(.*?)\1\s*\+\s*(?:''\s*\+\s*)?\(\s*(['"])(.*?)\3\s*\)((?:\.substring\(\d+\))+)"""
    for m in re.finditer(pattern, sHtml):
        text = m.group(4)
        for n in re.findall(r'substring\((\d+)\)', m.group(5)):
            text = text[int(n):]
        link = m.group(2) + text
        if link.startswith('//'):
            link = 'https:' + link
        if link.startswith('https://%s/get_video?' % host):
            return link
    return ''
