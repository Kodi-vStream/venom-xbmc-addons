# -*- coding: utf-8 -*-
# vStream https://github.com/Kodi-vStream/venom-xbmc-addons

import re
import json

from resources.lib.comaddon import siteManager
from resources.lib.gui.gui import cGui
from resources.lib.gui.hoster import cHosterGui
from resources.lib.handler.inputParameterHandler import cInputParameterHandler
from resources.lib.handler.outputParameterHandler import cOutputParameterHandler
from resources.lib.handler.requestHandler import cRequestHandler
from resources.lib.parser import cParser
from time import sleep


SITE_IDENTIFIER = 'livewatch'
SITE_NAME = 'LiveWatch'
SITE_DESC = 'Chaines TV en direct'

URL_MAIN = siteManager().getUrlMain(SITE_IDENTIFIER)
URL_API = siteManager().getDefaultProperty(SITE_IDENTIFIER, 'url_api')

SPORT_SPORTS = ('sport', 'showGenresTV')
#SPORT_GENRES = ('sports/matches', 'showGenres')
#SPORT_LIVE = ('json.php', 'showMovies')
SPORT_TV = ('sport', 'showGenresTV')
DOC_TV = ('doc', 'showGenresTV')
KID_TV = ('kid', 'showGenresTV')

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36'


# logo de chaines "imgur" trouvé sur https://iptv-org.github.io/
channelsSport = [
    ('LIGUE 1', 'https://www.lequipe.fr/_medias/img-photo-jpg/ligue-1-quelle-offre-d-abonnement-est-faite-pour-vous/1500000002258913/24:0,1176:768-828-552-75/dc2b0.jpg'),
    ('DAZN', 'https://www.leparisien.fr/resizer/8FSAVEdo2q647CsIBSewbUcPFzs=/932x582/cloudfront-eu-central-1.images.arcpublishing.com/lpguideshopping/3JMT5WW2B5AKREOR43CLU36ZK4.jpg'),
    ('BEIN SPORTS', 'https://i.imgur.com/RLrMBlm.png'),
    ('CANAL+!', 'https://i.imgur.com/5HcyMnW.png'),
    ('CANAL+ FOOT', 'https://upload.wikimedia.org/wikipedia/commons/e/eb/Canal%2BFoot.png'),
    ('FOOT+', 'https://i.imgur.com/qsLLyn4.png'),
    ('CANAL+ LIVE', 'https://thumb.canalplus.pro/bran/unsafe/384x/filters:quality(%7BimageQualityPercentage%7D)/image/66e020a7dbc19/uploads/media/CANALPENLIVE_FOND_NOIR.png'),
    ('CANAL+ SPORT', 'https://i.imgur.com/EOXnU15.png'),
    ('CANAL+ MOTO GP', 'https://i.imgur.com/CnJE2M0.png'),
#    'CANAL+ CHAMPIONS',
#    'CANAL+ PREMIER LEAGUE',
    ('EUROSPORT', 'https://i.imgur.com/s4jDnJh.png'),
    ('ELEVENSPORT', 'https://i.imgur.com/AOu4FXH.png'),
    ('AMAZON PRIME', 'https://actuneuf.com/sites/actuneuf.com/files/logo-prime-video_0.png'),
    ('RMC SPORT', 'https://play-lh.googleusercontent.com/q5ySKSzFqWTVr9kQQXI0F8aWe_F9tDmDyHHIsw-736EmCYN7RiLBgviytOyBAXhJ5lA'),
    ('AUTOMOTO', 'https://i.imgur.com/ebf2uc7.png'),
    ('GOLF', 'https://i.imgur.com/WHnddkg.png'),
    ('EQUIPE', 'https://i.imgur.com/t35zhM9.png'),
    ('EQUIDIA', 'https://i.imgur.com/QPpbRcZ.png')
]

channelsDoc = [
    ('ANIMAUX', 'https://i.imgur.com/FM9FVAG.png'),
    ('DISCOVERY', 'https://upload.wikimedia.org/wikipedia/commons/thumb/f/f1/2019_Discovery_logo.svg/960px-2019_Discovery_logo.svg.png'),
    ('HISTOIRE', 'https://i.imgur.com/hxuJXll.png'),
    ('NATIONAL GEO', 'https://upload.wikimedia.org/wikipedia/commons/thumb/f/fc/Natgeologo.svg/960px-Natgeologo.svg.png'),
    ('PLANETE', 'https://i.imgur.com/RMbMGMg.png'),
    ('SCIENCE & VIE', 'https://i.imgur.com/9ELsSMI.png'),
    ('USHUAIA', 'https://i.imgur.com/WjjlqbP.png')
]


channelsKid = [
    ('BOING', 'https://archive.org/download/logostvfr/boing.png'),
    ('BOOMERANG', 'https://archive.org/download/logostvfr/boomerang.png'),
    ('CANAL JUNIOR', 'https://archive.org/download/logostvfr/canal-j.png'),
    ('CANAL+ KIDS', 'https://archive.org/download/logostvfr/canal-plus-kids.png'),
    ('CARTOON NETWORK', 'https://archive.org/download/logostvfr/cartoon-network.png'),
    ('DISNEY', 'https://upload.wikimedia.org/wikipedia/commons/2/22/Official_Disney.com_Logo.jpg'),
    ('GULLI', 'https://archive.org/download/logostvfr/gulli.png'),
    ('NICKELODEON', 'https://archive.org/download/logostvfr/nickelodeon.png'),
    ('PIWI+', 'https://archive.org/download/logostvfr/piwi-plus.png'),
    ('TIJI', 'https://archive.org/download/logostvfr/tiji.png'),
]


def load():
    oGui = cGui()

    oOutputParameterHandler = cOutputParameterHandler()
    oOutputParameterHandler.addParameter('siteUrl', SPORT_TV[0])
    oGui.addDir(SITE_IDENTIFIER, SPORT_TV[1], 'Chaines sportives', 'sport.png', oOutputParameterHandler)

    oOutputParameterHandler.addParameter('siteUrl', DOC_TV[0])
    oGui.addDir(SITE_IDENTIFIER, DOC_TV[1], 'Chaines documentaires', 'doc.png', oOutputParameterHandler)

    oOutputParameterHandler.addParameter('siteUrl', KID_TV[0])
    oGui.addDir(SITE_IDENTIFIER, KID_TV[1], 'Chaines jeunesse', 'enfants.png', oOutputParameterHandler)

    # oOutputParameterHandler.addParameter('siteUrl', SPORT_GENRES[0])
    # oGui.addDir(SITE_IDENTIFIER, SPORT_GENRES[1], 'Par genres', 'genre_sport.png', oOutputParameterHandler)
    
    # oOutputParameterHandler.addParameter('siteUrl', SPORT_LIVE[0])
    # oGui.addDir(SITE_IDENTIFIER, SPORT_LIVE[1], 'En cours', 'replay.png', oOutputParameterHandler)

    oGui.setEndOfDirectory()


def showGenres():
    oGui = cGui()
    oInputParameterHandler = cInputParameterHandler()
    oOutputParameterHandler = cOutputParameterHandler()
    sUrl = oInputParameterHandler.getValue('siteUrl')
    oRequestHandler = cRequestHandler(URL_API + sUrl)
    try:
        links = oRequestHandler.request(jsonDecode=True)
        for sTitle in sorted(links['sports']):
            siteUrl = sUrl + '?sport=' + sTitle
            sDisplayTitle = sTitle.capitalize().replace('-', ' ')
            oOutputParameterHandler.addParameter('siteUrl', siteUrl)
            oOutputParameterHandler.addParameter('sMovieTitle', sTitle)
            oGui.addDir(SITE_IDENTIFIER, 'showSports', sDisplayTitle, 'sport.png', oOutputParameterHandler)
    except:
        pass

    oGui.setEndOfDirectory()


def showGenresTV():
    oGui = cGui()
    oInputParameterHandler = cInputParameterHandler()
    sUrl = oInputParameterHandler.getValue('siteUrl')
    
    if 'sport' in sUrl:
        chaines = channelsSport
    elif 'doc' in sUrl:
        chaines = channelsDoc
    else:
        chaines = channelsKid

    oOutputParameterHandler = cOutputParameterHandler()
    for sTitle, sThumb in chaines:
        oOutputParameterHandler.addParameter('sMovieTitle', sTitle)
        oOutputParameterHandler.addParameter('sThumb', sThumb)
        sDisplayTitle = sTitle.replace('!', '')
        oGui.addLink(SITE_IDENTIFIER, 'showTV', sDisplayTitle, sThumb, sDisplayTitle, oOutputParameterHandler)

    oGui.setEndOfDirectory()


def channelSort(channel):
    name = channel['name']
    return [
        int(part) if part.isdigit() else part.lower()
        for part in re.split(r'(\d+)', name)
    ]


def showTV():
    oGui = cGui()
    oRequestHandler = cRequestHandler(URL_API + 'north/channels?country=France', forceDNS=True) # &limit=0&category=Sport
    links = oRequestHandler.request()
    if not links.startswith('{'):
        oGui.setEndOfDirectory()
        return

    links = json.loads(links)

    oInputParameterHandler = cInputParameterHandler()
    sGenreTitle = oInputParameterHandler.getValue('sMovieTitle').replace(' ', '')
    sThumb = oInputParameterHandler.getValue('sThumb')

    #epgs = {}

    oOutputParameterHandler = cOutputParameterHandler()
    for channel in sorted(links['channels'], key=channelSort):
        sDesc = sTitle = channel['name'].split('(')[0].strip()
        sTitle = sTitle.replace(' HD', '').replace(' FHD', '').replace(' SD', '').replace(' 4K', '').replace(' ', '')
        
        if ('!' in sGenreTitle and sGenreTitle.replace('!', '') == sTitle) or sGenreTitle in sTitle:
            
            if 'PPV' in sTitle:
                continue

            sDisplayTitle = sDesc
            # source = channel.get('source', '')
            # quality = channel.get('quality', '')
            # if quality:
            #     sDisplayTitle += ' [%s]' % quality
            
            sHostUrl = 'stream/' + channel['id']
            sLogo = channel['logo']
            if not sLogo:
                sLogo = sThumb
            oOutputParameterHandler.addParameter('siteUrl', sHostUrl)
            oOutputParameterHandler.addParameter('sMovieTitle', sDesc)
            oOutputParameterHandler.addParameter('sThumb', sLogo)
            oGui.addMisc(SITE_IDENTIFIER, 'showHoster', sDisplayTitle, sLogo, sLogo, sDesc, oOutputParameterHandler)

    oGui.setEndOfDirectory()


def showSports():
    oGui = cGui()
    oInputParameterHandler = cInputParameterHandler()
    sTitle = oInputParameterHandler.getValue('sMovieTitle')
    siteUrl = oInputParameterHandler.getValue('siteUrl')

    oRequestHandler = cRequestHandler(URL_API + siteUrl)
    links = oRequestHandler.request(jsonDecode=True)

    oOutputParameterHandler = cOutputParameterHandler()
    
    for sports in links['events']:
#        sSportGenre = sports['sport']
        # if sSportGenre != sGenreTitle:
        #     continue

        sTitle = sports['title']
        isLive = sports['isLive']
        sDisplayTitle = sTitle
        if isLive:
            sDisplayTitle += ' [COLOR limegreen] - EN COURS[/COLOR]'
        sources = sports['sources']
        for source in sources:
            siteUrl = 'sports/streams?source=%s&id=%s' % (source['source'], source['id'])
            oOutputParameterHandler.addParameter('sMovieTitle', sTitle)
            oOutputParameterHandler.addParameter('siteUrl', siteUrl)
            oGui.addDir(SITE_IDENTIFIER, 'showLinks', sTitle, 'sport.png', oOutputParameterHandler)

    oGui.setEndOfDirectory()


def showLinks():
    oGui = cGui()

    oInputParameterHandler = cInputParameterHandler()
    sTitle = oInputParameterHandler.getValue('sMovieTitle')
    sUrl = oInputParameterHandler.getValue('siteUrl')

    links = getWithGrant(sUrl)

    oOutputParameterHandler = cOutputParameterHandler()
    if 'streams' in links:
        for link in links['streams']:
            lang = link['language']
            isHD = link['hd']
            sHostUrl = link['embedUrl']
    
            oOutputParameterHandler.addParameter('siteUrl', sHostUrl)
            oOutputParameterHandler.addParameter('sMovieTitle', sTitle)
            sDisplayTitle = '%s [%s] (%s)' % (sTitle, 'HD' if isHD else '', lang)
            oGui.addLink(SITE_IDENTIFIER, 'showHosters', sDisplayTitle, 'sport.png', sDisplayTitle, oOutputParameterHandler)

    oGui.setEndOfDirectory()


def showLink():
    oGui = cGui()
    oInputParameterHandler = cInputParameterHandler()
    sTitle = oInputParameterHandler.getValue('sMovieTitle')
    siteUrl = oInputParameterHandler.getValue('siteUrl')

    oRequestHandler = cRequestHandler(URL_API + 'sports?' + siteUrl, forceDNS=True)
    links = oRequestHandler.request(jsonDecode=True)

    oOutputParameterHandler = cOutputParameterHandler()
    for link in links:
        lang = link['language']
        isHD = link['hd']
        sHostUrl = link['embedUrl']

        oOutputParameterHandler.addParameter('siteUrl', sHostUrl)
        oOutputParameterHandler.addParameter('sMovieTitle', sTitle)
        sDisplayTitle = '%s [%s] (%s)' % (sTitle, 'HD' if isHD else '', lang)
        oGui.addLink(SITE_IDENTIFIER, 'showHosters', sDisplayTitle, 'sport.png', sDisplayTitle, oOutputParameterHandler)

    oGui.setEndOfDirectory()


def showHoster():
    oGui = cGui()
    oHosterGui = cHosterGui()
    oParser = cParser()
    oInputParameterHandler = cInputParameterHandler()
    sUrl = oInputParameterHandler.getValue('siteUrl')
    sThumb = oInputParameterHandler.getValue('sThumb')
    sDesc = oInputParameterHandler.getValue('sDesc')
    sMovieTitle = oInputParameterHandler.getValue('sMovieTitle')

    links = getWithGrant(sUrl)

    slug = sUrl.split('/')[1]
    sUrl = sUrl.replace('stream', 'tv')
    
    sPattern = 'PLAY_TOKEN *= *"([^"]+)'
    oHoster = oHosterGui.getHoster('lien_direct')
    for link in links:
        sHosterUrl = link.get('iframe_url', link.get('stream_url', ''))
        if not sHosterUrl:
            continue

        apiKey = sHosterUrl.split('=')[-1]

# Northlive TV Edge API
# endpoints:
#     {"GET ?route=tv":"Catalogue TV (player_url par chaîne)",
#      "GET ?route=tv&slug={slug}":"Une chaîne avec player",
#      "GET ?route=tv/{slug}/player":"Player HTML (iframe)",
#      "POST ?route=unlock":"Déchiffrement URL après captcha BlinkFlux"}
        oRequestHandler = cRequestHandler(sHosterUrl, forceDNS=True)
        sHtmlContent = oRequestHandler.request()
        aResult = oParser.parse(sHtmlContent, sPattern)
        if aResult[0]:
            playToken = aResult[1][0]
            sHosterUrl = sHosterUrl.replace(sUrl +'/player', 'play_url')
            oRequestHandler = cRequestHandler(sHosterUrl, forceDNS=True)
            oRequestHandler.setRequestType(1)
            oRequestHandler.addHeaderEntry('Referer', sHosterUrl)
            oRequestHandler.addHeaderEntry('Authorization', 'Bearer %s' % apiKey)
            params = '{"apiKey":"%s","slug":"%s","play_token":"%s"}' % (apiKey, slug, playToken)
            oRequestHandler.addParametersLine(params)
            ret = oRequestHandler.request(True)
            sHosterUrl = ret.get('url', '')
            if sHosterUrl:
                sDisplayTitle = sMovieTitle
                oHoster.setDisplayName(sDisplayTitle)
                oHoster.setFileName(sMovieTitle)
                oHoster.setMediaInfo(sDesc)
                oHosterGui.showHoster(oGui, oHoster, sHosterUrl, sThumb)

    oGui.setEndOfDirectory()
    

def getWithGrant(sUrl):
    data = ''
    oRequestHandler = cRequestHandler(URL_API + 'play/ticket', forceDNS=True)
    oRequestHandler.setRequestType(1)
    oRequestHandler.addHeaderEntry('Referer', URL_MAIN)
    oRequestHandler.addHeaderEntry('User-Agent', UA)
    try:
        ret = oRequestHandler.request(jsonDecode=True)
    except:
        ret=''

    if 'ticket' in ret:
        sleep(2)  # ret["min_wait"] = 2.0
        oRequestHandler = cRequestHandler(URL_API + 'play/grant', forceDNS=True)
        oRequestHandler.setRequestType(1)
        oRequestHandler.addHeaderEntry('User-Agent', UA)
        oRequestHandler.addJSONEntry('ticket', ret["ticket"])
        try:
            ret = oRequestHandler.request(jsonDecode=True)
        except:
            ret=''

        if ret:
            oRequestHandler = cRequestHandler(URL_API + 'north/' + sUrl, forceDNS=True)
            oRequestHandler.addHeaderEntry('Referer', URL_MAIN)
            oRequestHandler.addHeaderEntry('User-Agent', UA)
            oRequestHandler.addHeaderEntry('X-Play-Grant', ret["grant"])
            try:
                data = oRequestHandler.request(jsonDecode=True)
                if 'sources' in data:
                    return data.get('sources')
            except:
                pass
            
        
    return []

