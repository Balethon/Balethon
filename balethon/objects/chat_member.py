from . import Object
from balethon import enums, objects


class ChatMember(Object):

    @classmethod
    def from_protobuf(cls, protobuf_data):
        if not protobuf_data.is_admin.value:
            status = enums.ChatMemberStatus.MEMBER
        elif protobuf_data.is_admin.value and not protobuf_data.promoter_user_id.value:
            status = enums.ChatMemberStatus.CREATOR
        else:
            status = enums.ChatMemberStatus.ADMINISTRATOR

        return cls(
            is_member=True,
            can_send_media=protobuf_data.permissions.send_media.value,
            can_send_gif_stickers=protobuf_data.permissions.send_gif_stickers.value,
            can_forward_message_from=protobuf_data.permissions.forward_message_from.value,
            can_send_gift_packet=protobuf_data.permissions.send_gift_packet.value,
            can_send_link_message=protobuf_data.permissions.send_link_message.value,
            can_send_forwarded_message=protobuf_data.permissions.send_forwarded_message.value,
            can_kick_user=protobuf_data.permissions.kick_user,
            can_send_message=protobuf_data.permissions.send_message,
            can_see_members=protobuf_data.permissions.see_members,
            can_add_story=protobuf_data.permissions.add_story.value,
            user=objects.User(id=str(objects.ChatId(peer_id=protobuf_data.uid, peer_type=1))),
            status=status,
            can_change_info=protobuf_data.permissions.change_info,
            can_delete_messages=protobuf_data.permissions.delete_message,
            can_invite_users=protobuf_data.permissions.invite_user,
            can_restrict_members=protobuf_data.permissions.add_admin,
            can_pin_messages=protobuf_data.permissions.pin_message,
            can_promote_members=protobuf_data.permissions.add_admin,
            can_send_messages=protobuf_data.permissions.send_message,
            can_send_media_messages=protobuf_data.permissions.send_media.value
        )

    def __init__(
            self,
            is_member: bool = None,
            can_send_media: bool = None,
            can_send_gif_stickers: bool = None,
            can_forward_message_from: bool = None,
            can_send_gift_packet: bool = None,
            can_send_link_message: bool = None,
            can_send_forwarded_message: bool = None,
            can_kick_user: bool = None,
            can_send_message: bool = None,
            can_see_members: bool = None,
            can_add_story: bool = None,
            user: "objects.User" = None,
            status: "enums.ChatMemberStatus" = None,
            can_change_info: bool = None,
            can_delete_messages: bool = None,
            can_invite_users: bool = None,
            can_restrict_members: bool = None,
            can_pin_messages: bool = None,
            can_promote_members: bool = None,
            can_send_messages: bool = None,
            can_send_media_messages: bool = None,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.is_member: bool = is_member
        self.can_send_media: bool = can_send_media
        self.can_send_gif_stickers: bool = can_send_gif_stickers
        self.can_forward_message_from: bool = can_forward_message_from
        self.can_send_gift_packet: bool = can_send_gift_packet
        self.can_send_link_message: bool = can_send_link_message
        self.can_send_forwarded_message: bool = can_send_forwarded_message
        self.can_kick_user: bool = can_kick_user
        self.can_send_message: bool = can_send_message
        self.can_see_members: bool = can_see_members
        self.can_add_story: bool = can_add_story
        self.user: "objects.User" = user
        self.status: "enums.ChatMemberStatus" = status
        self.can_change_info: bool = can_change_info
        self.can_delete_messages: bool = can_delete_messages
        self.can_invite_users: bool = can_invite_users
        self.can_restrict_members: bool = can_restrict_members
        self.can_pin_messages: bool = can_pin_messages
        self.can_promote_members: bool = can_promote_members
        self.can_send_messages: bool = can_send_messages
        self.can_send_media_messages: bool = can_send_media_messages
