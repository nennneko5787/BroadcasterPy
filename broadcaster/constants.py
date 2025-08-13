from httpx import AsyncClient

HTTP = AsyncClient()

SERVICE_CONFIG_ID = "4fc10100-5f7a-4470-899b-280835760c07"
TEMPLATE_NAME = "MinecraftLobby"
TITLE_ID = "896928775"
CREATE_SESSION = (
    "https://sessiondirectory.xboxlive.com/serviceconfigs/"
    + SERVICE_CONFIG_ID
    + "/sessionTemplates/"
    + TEMPLATE_NAME
    + "/sessions/{0}"
)
JOIN_SESSION = "https://sessiondirectory.xboxlive.com/handles/{0}/session"

PLAYFAB_LOGIN = "https://20ca2.playfabapi.com/Client/LoginWithXbox"
START_SESSION = (
    "https://authorization.franchise.minecraft-services.net/api/v1.0/session/start"
)
RTC_WEBSOCKET_FORMAT = (
    "wss://signal.franchise.minecraft-services.net/ws/v1.0/signaling/{0}"
)

RTA_WEBSOCKET = "wss://rta.xboxlive.com/connect"
CREATE_HANDLE = "https://sessiondirectory.xboxlive.com/handles"

PEOPLE = "https://social.xboxlive.com/users/me/people/xuid({0})"
USER_PRESENCE = (
    "https://userpresence.xboxlive.com/users/xuid({0})/devices/current/titles/current"
)
FOLLOWERS = "https://peoplehub.xboxlive.com/users/me/people/followers"
SOCIAL = "https://peoplehub.xboxlive.com/users/me/people/social"
SOCIAL_SUMMARY = "https://social.xboxlive.com/users/me/summary"
FOLLOWER = "https://social.xboxlive.com/users/me/people/follower/xuid({0})"
PROFILE_SETTINGS = (
    "https://profile.xboxlive.com/users/xuid({0})/profile/settings?settings=Gamertag"
)

GALLELY = "https://persona.franchise.minecraft-services.net/api/v1.0/gallery"

ConnectionTypeWebRTC = 3

MAX_FRIENDS = 2000
