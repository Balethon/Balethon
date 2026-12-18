from .get_my_description import GetMyDescription
from .get_my_name import GetMyName
from .get_my_short_description import GetMyShortDescription
from .remove_my_profile_photo import RemoveMyProfilePhoto
from .set_my_description import SetMyDescription
from .set_my_name import SetMyName
from .set_my_settings import SetMySettings
from .set_my_short_description import SetMyShortDescription


class Settings(
    GetMyDescription,
    GetMyName,
    GetMyShortDescription,
    RemoveMyProfilePhoto,
    SetMyDescription,
    SetMyName,
    SetMySettings,
    SetMyShortDescription
):
    pass
