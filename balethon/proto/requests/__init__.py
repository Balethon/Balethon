from .abacus_pb2 import *
from .auth_pb2 import *
from .configs_pb2 import *
from .files_pb2 import *
from .groups_pb2 import *
from .ketf_pb2 import *
from .magazine_pb2 import *
from .messaging_pb2 import *
from .poll_pb2 import *
from .presence_pb2 import *
from .request_pb2 import *
from .search_pb2 import *
from .story_pb2 import *
from .users_pb2 import *

GetMessageViews.service_name = "bale.abacus.v1.Abacus"
GetMessageViews.method = "GetMessageViews"
GetMessageViews.http2 = False

MessageSetReaction.service_name = "bale.abacus.v1.Abacus"
MessageSetReaction.method = "MessageSetReaction"
MessageSetReaction.http2 = False

MessageRemoveReaction.service_name = "bale.abacus.v1.Abacus"
MessageRemoveReaction.method = "MessageRemoveReaction"
MessageRemoveReaction.http2 = False

MessageReactionsRead.service_name = "bale.abacus.v1.Abacus"
MessageReactionsRead.method = "MessageReactionsRead"
MessageReactionsRead.http2 = False

GetMessageReactionsList.service_name = "bale.abacus.v1.Abacus"
GetMessageReactionsList.method = "GetMessageReactionsList"
GetMessageReactionsList.http2 = False

GetMessagesReactions.service_name = "bale.abacus.v1.Abacus"
GetMessagesReactions.method = "GetMessagesReactions"
GetMessagesReactions.http2 = False

LoadReactions.service_name = "bale.abacus.v1.Abacus"
LoadReactions.method = "LoadReactions"
LoadReactions.http2 = False

GetShowReactionFlag.service_name = "bale.abacus.v1.Abacus"
GetShowReactionFlag.method = "GetShowReactionFlag"
GetShowReactionFlag.http2 = False

EnableShowReactionFlag.service_name = "bale.abacus.v1.Abacus"
EnableShowReactionFlag.method = "EnableShowReactionFlag"
EnableShowReactionFlag.http2 = False

StartPhoneAuth.service_name = "bale.auth.v1.Auth"
StartPhoneAuth.method = "StartPhoneAuth"
StartPhoneAuth.http2 = True

ValidateCode.service_name = "bale.auth.v1.Auth"
ValidateCode.method = "ValidateCode"
ValidateCode.http2 = True

ValidatePassword.service_name = "bale.auth.v1.Auth"
ValidatePassword.method = "ValidatePassword"
ValidatePassword.http2 = True

SignUp.service_name = "bale.auth.v1.Auth"
SignUp.method = "SignUp"
SignUp.http2 = True

TerminateAllSessions.service_name = "bale.auth.v1.Auth"
TerminateAllSessions.method = "TerminateAllSessions"
TerminateAllSessions.http2 = True

GetJWTToken.service_name = "bale.auth.v1.Auth"
GetJWTToken.method = "GetJWTToken"
GetJWTToken.http2 = True

SignOut.service_name = "bale.auth.v1.Auth"
SignOut.method = "SignOut"
SignOut.http2 = True

EditParameter.service_name = "bale.v1.Configs"
EditParameter.method = "EditParameter"
EditParameter.http2 = False

GetParameters.service_name = "bale.v1.Configs"
GetParameters.method = "GetParameters"
GetParameters.http2 = False

GetInAppUpdate.service_name = "bale.v1.Configs"
GetInAppUpdate.method = "GetInAppUpdate"
GetInAppUpdate.http2 = False

GetNasimFileUploadUrl.service_name = "ai.bale.server.Files"
GetNasimFileUploadUrl.method = "GetNasimFileUploadUrl"
GetNasimFileUploadUrl.http2 = False

GetNasimFileUploadResume.service_name = "ai.bale.server.Files"
GetNasimFileUploadResume.method = "GetNasimFileUploadResume"
GetNasimFileUploadResume.http2 = False

FileUploadCancel.service_name = "ai.bale.server.Files"
FileUploadCancel.method = "FileUploadCancel"
FileUploadCancel.http2 = False

GetUploadLimits.service_name = "ai.bale.server.Files"
GetUploadLimits.method = "GetUploadLimits"
GetUploadLimits.http2 = False

GetNasimFileUrl.service_name = "ai.bale.server.Files"
GetNasimFileUrl.method = "GetNasimFileUrl"
GetNasimFileUrl.http2 = False

GetNasimFileUrls.service_name = "ai.bale.server.Files"
GetNasimFileUrls.method = "GetNasimFileUrls"
GetNasimFileUrls.http2 = False

GetNasimFilePublicUrl.service_name = "ai.bale.server.Files"
GetNasimFilePublicUrl.method = "GetNasimFilePublicUrl"
GetNasimFilePublicUrl.http2 = False

GetFileHashes.service_name = "ai.bale.server.Files"
GetFileHashes.method = "GetFileHashes"
GetFileHashes.http2 = False

JoinGroup.service_name = "bale.groups.v1.Groups"
JoinGroup.method = "JoinGroup"
JoinGroup.http2 = False

JoinPublicGroup.service_name = "bale.groups.v1.Groups"
JoinPublicGroup.method = "JoinPublicGroup"
JoinPublicGroup.http2 = False

LeaveGroup.service_name = "bale.groups.v1.Groups"
LeaveGroup.method = "LeaveGroup"
LeaveGroup.http2 = False

GetFullGroup.service_name = "bale.groups.v1.Groups"
GetFullGroup.method = "GetFullGroup"
GetFullGroup.http2 = False

PinMessage.service_name = "bale.groups.v1.Groups"
PinMessage.method = "PinMessage"
PinMessage.http2 = False

EditGroupAvatar.service_name = "bale.groups.v1.Groups"
EditGroupAvatar.method = "EditGroupAvatar"
EditGroupAvatar.http2 = False

LoadGroupAvatars.service_name = "bale.groups.v1.Groups"
LoadGroupAvatars.method = "LoadGroupAvatars"
LoadGroupAvatars.http2 = False

RemoveGroupAvatar.service_name = "bale.groups.v1.Groups"
RemoveGroupAvatar.method = "RemoveGroupAvatar"
RemoveGroupAvatar.http2 = False

EditGroupTitle.service_name = "bale.groups.v1.Groups"
EditGroupTitle.method = "EditGroupTitle"
EditGroupTitle.http2 = False

EditGroupAbout.service_name = "bale.groups.v1.Groups"
EditGroupAbout.method = "EditGroupAbout"
EditGroupAbout.http2 = False

RevokeInviteUrl.service_name = "bale.groups.v1.Groups"
RevokeInviteUrl.method = "RevokeInviteUrl"
RevokeInviteUrl.http2 = False

UnBanUser.service_name = "bale.groups.v1.Groups"
UnBanUser.method = "UnBanUser"
UnBanUser.http2 = False

KickUser.service_name = "bale.groups.v1.Groups"
KickUser.method = "KickUser"
KickUser.http2 = False

GetGroupInviteURL.service_name = "bale.groups.v1.Groups"
GetGroupInviteURL.method = "GetGroupInviteURL"
GetGroupInviteURL.http2 = False

InviteUsers.service_name = "bale.groups.v1.Groups"
InviteUsers.method = "InviteUsers"
InviteUsers.http2 = False

SetMemberPermissions.service_name = "bale.groups.v1.Groups"
SetMemberPermissions.method = "SetMemberPermissions"
SetMemberPermissions.http2 = False

LoadMembers.service_name = "bale.groups.v1.Groups"
LoadMembers.method = "LoadMembers"
LoadMembers.http2 = False

GetGroupMembersCount.service_name = "bale.groups.v1.Groups"
GetGroupMembersCount.method = "GetGroupMembersCount"
GetGroupMembersCount.http2 = False

RemoveSinglePin.service_name = "bale.groups.v1.Groups"
RemoveSinglePin.method = "RemoveSinglePin"
RemoveSinglePin.http2 = False

RemovePin.service_name = "bale.groups.v1.Groups"
RemovePin.method = "RemovePin"
RemovePin.http2 = False

RemoveUserAdmin.service_name = "bale.groups.v1.Groups"
RemoveUserAdmin.method = "RemoveUserAdmin"
RemoveUserAdmin.http2 = False

GetGroupPreview.service_name = "bale.groups.v1.Groups"
GetGroupPreview.method = "GetGroupPreview"
GetGroupPreview.http2 = False

TransferOwnership.service_name = "bale.groups.v1.Groups"
TransferOwnership.method = "TransferOwnership"
TransferOwnership.http2 = False

SetMemberCustomTitle.service_name = "bale.groups.v1.Groups"
SetMemberCustomTitle.method = "SetMemberCustomTitle"
SetMemberCustomTitle.http2 = False

CreateGroup.service_name = "bale.groups.v1.Groups"
CreateGroup.method = "CreateGroup"
CreateGroup.http2 = False

CreateGroupWelcomeMessage.service_name = "bale.groups.v1.Groups"
CreateGroupWelcomeMessage.method = "CreateGroupWelcomeMessage"
CreateGroupWelcomeMessage.http2 = False

EditGroupWelcomeMessage.service_name = "bale.groups.v1.Groups"
EditGroupWelcomeMessage.method = "EditGroupWelcomeMessage"
EditGroupWelcomeMessage.http2 = False

GetGroupWelcomeMessages.service_name = "bale.groups.v1.Groups"
GetGroupWelcomeMessages.method = "GetGroupWelcomeMessages"
GetGroupWelcomeMessages.http2 = False

DeleteGroupWelcomeMessage.service_name = "bale.groups.v1.Groups"
DeleteGroupWelcomeMessage.method = "DeleteGroupWelcomeMessage"
DeleteGroupWelcomeMessage.http2 = False

GetMyGroups.service_name = "bale.groups.v1.Groups"
GetMyGroups.method = "GetMyGroups"
GetMyGroups.http2 = False

GetMutualGroups.service_name = "bale.groups.v1.Groups"
GetMutualGroups.method = "GetMutualGroups"
GetMutualGroups.http2 = False

GetGroupRecommendations.service_name = "bale.groups.v1.Groups"
GetGroupRecommendations.method = "GetGroupRecommendations"
GetGroupRecommendations.http2 = False

GetBannedUsers.service_name = "bale.groups.v1.Groups"
GetBannedUsers.method = "GetBannedUsers"
GetBannedUsers.http2 = False

SetSlowMode.service_name = "bale.groups.v1.Groups"
SetSlowMode.method = "SetSlowMode"
SetSlowMode.http2 = False

SetAvailableReactions.service_name = "bale.groups.v1.Groups"
SetAvailableReactions.method = "SetAvailableReactions"
SetAvailableReactions.http2 = False

SetCanSeeHistory.service_name = "bale.groups.v1.Groups"
SetCanSeeHistory.method = "SetCanSeeHistory"
SetCanSeeHistory.http2 = False

SetRestriction.service_name = "bale.groups.v1.Groups"
SetRestriction.method = "SetRestriction"
SetRestriction.http2 = False

AddDiscussionGroupAdmin.service_name = "bale.groups.v1.Groups"
AddDiscussionGroupAdmin.method = "AddDiscussionGroupAdmin"
AddDiscussionGroupAdmin.http2 = False

LoadGroups.service_name = "bale.groups.v1.Groups"
LoadGroups.method = "LoadGroups"
LoadGroups.http2 = False

RemoveDiscussionGroup.service_name = "bale.groups.v1.Groups"
RemoveDiscussionGroup.method = "RemoveDiscussionGroup"
RemoveDiscussionGroup.http2 = False

SetTopics.service_name = "bale.groups.v1.Groups"
SetTopics.method = "SetTopics"
SetTopics.http2 = False

GetMemberPermissions.service_name = "bale.groups.v1.Groups"
GetMemberPermissions.method = "GetMemberPermissions"
GetMemberPermissions.http2 = False

FetchGroupAdmins.service_name = "bale.groups.v1.Groups"
FetchGroupAdmins.method = "FetchGroupAdmins"
FetchGroupAdmins.http2 = False

EditChannelNick.service_name = "bale.groups.v1.Groups"
EditChannelNick.method = "EditChannelNick"
EditChannelNick.http2 = False

SetGroupDefaultPermissions.service_name = "bale.groups.v1.Groups"
SetGroupDefaultPermissions.method = "SetGroupDefaultPermissions"
SetGroupDefaultPermissions.http2 = False

SetMessageCategories.service_name = "bale.groups.v1.Groups"
SetMessageCategories.method = "SetMessageCategories"
SetMessageCategories.http2 = False

SendInlineCallback.service_name = "bale.ketf.v1.Ketf"
SendInlineCallback.method = "SendInlineCallback"
SendInlineCallback.http2 = False

GetBotInfo.service_name = "bale.ketf.v1.Ketf"
GetBotInfo.method = "GetBotInfo"
GetBotInfo.http2 = False

GetBotGroupPermissions.service_name = "bale.ketf.v1.Ketf"
GetBotGroupPermissions.method = "GetBotGroupPermissions"
GetBotGroupPermissions.http2 = False

GetBotWhiteList.service_name = "bale.ketf.v1.Ketf"
GetBotWhiteList.method = "GetBotWhiteList"
GetBotWhiteList.http2 = False

UpvotePost.service_name = "bale.magazine.v1.Magazine"
UpvotePost.method = "UpvotePost"
UpvotePost.http2 = False

RevokeUpvotedPost.service_name = "bale.magazine.v1.Magazine"
RevokeUpvotedPost.method = "RevokeUpvotedPost"
RevokeUpvotedPost.http2 = False

GetMessageUpvoters.service_name = "bale.magazine.v1.Magazine"
GetMessageUpvoters.method = "GetMessageUpvoters"
GetMessageUpvoters.http2 = False

GetMyUpvotes.service_name = "bale.magazine.v1.Magazine"
GetMyUpvotes.method = "GetMyUpvotes"
GetMyUpvotes.http2 = False

SendMessage.service_name = "bale.messaging.v2.Messaging"
SendMessage.method = "SendMessage"
SendMessage.http2 = False

UpdateMessage.service_name = "bale.messaging.v2.Messaging"
UpdateMessage.method = "UpdateMessage"
UpdateMessage.http2 = False

DeleteMessage.service_name = "bale.messaging.v2.Messaging"
DeleteMessage.method = "DeleteMessage"
DeleteMessage.http2 = False

ForwardMessages.service_name = "bale.messaging.v2.Messaging"
ForwardMessages.method = "ForwardMessages"
ForwardMessages.http2 = False

LoadHistory.service_name = "bale.messaging.v2.Messaging"
LoadHistory.method = "LoadHistory"
LoadHistory.http2 = False

PinMessages.service_name = "bale.messaging.v2.Messaging"
PinMessages.method = "PinMessages"
PinMessages.http2 = False

UnPinMessages.service_name = "bale.messaging.v2.Messaging"
UnPinMessages.method = "UnPinMessages"
UnPinMessages.http2 = False

LoadPinnedMessages.service_name = "bale.messaging.v2.Messaging"
LoadPinnedMessages.method = "LoadPinnedMessages"
LoadPinnedMessages.http2 = False

SendMultiMediaMessage.service_name = "bale.messaging.v2.Messaging"
SendMultiMediaMessage.method = "SendMultiMediaMessage"
SendMultiMediaMessage.http2 = False

LoadDialogs.service_name = "bale.messaging.v2.Messaging"
LoadDialogs.method = "LoadDialogs"
LoadDialogs.http2 = False

LoadPeers.service_name = "bale.messaging.v2.Messaging"
LoadPeers.method = "LoadPeers"
LoadPeers.http2 = False

LoadPeerDialogs.service_name = "bale.messaging.v2.Messaging"
LoadPeerDialogs.method = "LoadPeerDialogs"
LoadPeerDialogs.http2 = False

CreateTopic.service_name = "bale.messaging.v2.Messaging"
CreateTopic.method = "CreateTopic"
CreateTopic.http2 = False

GetTopics.service_name = "bale.messaging.v2.Messaging"
GetTopics.method = "GetTopics"
GetTopics.http2 = False

EditTopic.service_name = "bale.messaging.v2.Messaging"
EditTopic.method = "EditTopic"
EditTopic.http2 = False

DeleteTopic.service_name = "bale.messaging.v2.Messaging"
DeleteTopic.method = "DeleteTopic"
DeleteTopic.http2 = False

PinTopics.service_name = "bale.messaging.v2.Messaging"
PinTopics.method = "PinTopics"
PinTopics.http2 = False

UnpinTopics.service_name = "bale.messaging.v2.Messaging"
UnpinTopics.method = "UnpinTopics"
UnpinTopics.http2 = False

GetTopicByID.service_name = "bale.messaging.v2.Messaging"
GetTopicByID.method = "GetTopicByID"
GetTopicByID.http2 = False

SetTopicsView.service_name = "bale.messaging.v2.Messaging"
SetTopicsView.method = "SetTopicsView"
SetTopicsView.http2 = False

ClearTopic.service_name = "bale.messaging.v2.Messaging"
ClearTopic.method = "ClearTopic"
ClearTopic.http2 = False

ReorderPinnedTopics.service_name = "bale.messaging.v2.Messaging"
ReorderPinnedTopics.method = "ReorderPinnedTopics"
ReorderPinnedTopics.http2 = False

MarkDialogsAsUnread.service_name = "bale.messaging.v2.Messaging"
MarkDialogsAsUnread.method = "MarkDialogsAsUnread"
MarkDialogsAsUnread.http2 = False

PinDialogs.service_name = "bale.messaging.v2.Messaging"
PinDialogs.method = "PinDialogs"
PinDialogs.http2 = False

UnpinDialogs.service_name = "bale.messaging.v2.Messaging"
UnpinDialogs.method = "UnpinDialogs"
UnpinDialogs.http2 = False

LoadPinnedDialogs.service_name = "bale.messaging.v2.Messaging"
LoadPinnedDialogs.method = "LoadPinnedDialogs"
LoadPinnedDialogs.http2 = False

LoadGroupedDialogs.service_name = "bale.messaging.v2.Messaging"
LoadGroupedDialogs.method = "LoadGroupedDialogs"
LoadGroupedDialogs.http2 = False

ReorderPinnedDialogs.service_name = "bale.messaging.v2.Messaging"
ReorderPinnedDialogs.method = "ReorderPinnedDialogs"
ReorderPinnedDialogs.http2 = False

ArchiveDialogs.service_name = "bale.messaging.v2.Messaging"
ArchiveDialogs.method = "ArchiveDialogs"
ArchiveDialogs.http2 = False

UnArchiveDialogs.service_name = "bale.messaging.v2.Messaging"
UnArchiveDialogs.method = "UnArchiveDialogs"
UnArchiveDialogs.http2 = False

LoadArchived.service_name = "bale.messaging.v2.Messaging"
LoadArchived.method = "LoadArchived"
LoadArchived.http2 = False

MarkDialogsAsRead.service_name = "bale.messaging.v2.Messaging"
MarkDialogsAsRead.method = "MarkDialogsAsRead"
MarkDialogsAsRead.http2 = False

LoadFolderDialogs.service_name = "bale.messaging.v2.Messaging"
LoadFolderDialogs.method = "LoadFolderDialogs"
LoadFolderDialogs.http2 = False

LoadFolders.service_name = "bale.messaging.v2.Messaging"
LoadFolders.method = "LoadFolders"
LoadFolders.http2 = False

CreateFolder.service_name = "bale.messaging.v2.Messaging"
CreateFolder.method = "CreateFolder"
CreateFolder.http2 = False

EditFolder.service_name = "bale.messaging.v2.Messaging"
EditFolder.method = "EditFolder"
EditFolder.http2 = False

DeleteFolder.service_name = "bale.messaging.v2.Messaging"
DeleteFolder.method = "DeleteFolder"
DeleteFolder.http2 = False

ReorderFolders.service_name = "bale.messaging.v2.Messaging"
ReorderFolders.method = "ReorderFolders"
ReorderFolders.http2 = False

CreateReservedFolder.service_name = "bale.messaging.v2.Messaging"
CreateReservedFolder.method = "CreateReservedFolder"
CreateReservedFolder.http2 = False

CreateThread.service_name = "bale.messaging.v2.Messaging"
CreateThread.method = "CreateThread"
CreateThread.http2 = False

DeleteChat.service_name = "bale.messaging.v2.Messaging"
DeleteChat.method = "DeleteChat"
DeleteChat.http2 = False

ClearChat.service_name = "bale.messaging.v2.Messaging"
ClearChat.method = "ClearChat"
ClearChat.http2 = False

MessageRead.service_name = "bale.messaging.v2.Messaging"
MessageRead.method = "MessageRead"
MessageRead.http2 = False

GetMessagesRepliesInfo.service_name = "bale.messaging.v2.Messaging"
GetMessagesRepliesInfo.method = "GetMessagesRepliesInfo"
GetMessagesRepliesInfo.http2 = False

GetDiscussionMessage.service_name = "bale.messaging.v2.Messaging"
GetDiscussionMessage.method = "GetDiscussionMessage"
GetDiscussionMessage.http2 = False

MessageReceived.service_name = "bale.messaging.v2.Messaging"
MessageReceived.method = "MessageReceived"
MessageReceived.http2 = False

LoadReplies.service_name = "bale.messaging.v2.Messaging"
LoadReplies.method = "LoadReplies"
LoadReplies.http2 = False

MentionRead.service_name = "bale.messaging.v2.Messaging"
MentionRead.method = "MentionRead"
MentionRead.http2 = False

FetchProtectedMessage.service_name = "bale.messaging.v2.Messaging"
FetchProtectedMessage.method = "FetchProtectedMessage"
FetchProtectedMessage.http2 = False

Vote.service_name = "bale.poll.v1.Poll"
Vote.method = "Vote"
Vote.http2 = False

CreatePoll.service_name = "bale.poll.v1.Poll"
CreatePoll.method = "CreatePoll"
CreatePoll.http2 = False

GetFullPollResult.service_name = "bale.poll.v1.Poll"
GetFullPollResult.method = "GetFullPollResult"
GetFullPollResult.http2 = False

GetPollResults.service_name = "bale.poll.v1.Poll"
GetPollResults.method = "GetPollResults"
GetPollResults.http2 = False

ClosePoll.service_name = "bale.poll.v1.Poll"
ClosePoll.method = "ClosePoll"
ClosePoll.http2 = False

SetOnline.service_name = "bale.presence.v1.Presence"
SetOnline.method = "SetOnline"
SetOnline.http2 = False

Typing.service_name = "bale.presence.v1.Presence"
Typing.method = "Typing"
Typing.http2 = False

GetUsersPresence.service_name = "bale.presence.v1.Presence"
GetUsersPresence.method = "GetUsersPresence"
GetUsersPresence.http2 = False

SearchPeer.service_name = "bale.search.v1.Search"
SearchPeer.method = "SearchPeer"
SearchPeer.http2 = False

SearchMembers.service_name = "bale.search.v1.Search"
SearchMembers.method = "SearchMembers"
SearchMembers.http2 = False

SearchMessages.service_name = "bale.search.v1.Search"
SearchMessages.method = "SearchMessages"
SearchMessages.http2 = False

GetAllStories.service_name = "bale.story.v1.Story"
GetAllStories.method = "GetAllStories"
GetAllStories.http2 = False

GetStoryById.service_name = "bale.story.v1.Story"
GetStoryById.method = "GetStoryById"
GetStoryById.http2 = False

GetStoriesByList.service_name = "bale.story.v1.Story"
GetStoriesByList.method = "GetStoriesByList"
GetStoriesByList.http2 = False

GetStories.service_name = "bale.story.v1.Story"
GetStories.method = "GetStories"
GetStories.http2 = False

GetChannelStories.service_name = "bale.story.v1.Story"
GetChannelStories.method = "GetChannelStories"
GetChannelStories.http2 = False

GetStoryReactionEmojis.service_name = "bale.story.v1.Story"
GetStoryReactionEmojis.method = "GetStoryReactionEmojis"
GetStoryReactionEmojis.http2 = False

GetDefaultStoryBackgrounds.service_name = "bale.story.v1.Story"
GetDefaultStoryBackgrounds.method = "GetDefaultStoryBackgrounds"
GetDefaultStoryBackgrounds.http2 = False

GetStoryTags.service_name = "bale.story.v1.Story"
GetStoryTags.method = "GetStoryTags"
GetStoryTags.http2 = False

GetMostPopularStories.service_name = "bale.story.v1.Story"
GetMostPopularStories.method = "GetMostPopularStories"
GetMostPopularStories.http2 = False

GetViewers.service_name = "bale.story.v1.Story"
GetViewers.method = "GetViewers"
GetViewers.http2 = False

GetViewersCount.service_name = "bale.story.v1.Story"
GetViewersCount.method = "GetViewersCount"
GetViewersCount.http2 = False

GetStoryWidgets.service_name = "bale.story.v1.Story"
GetStoryWidgets.method = "GetStoryWidgets"
GetStoryWidgets.http2 = False

AddStory.service_name = "bale.story.v1.Story"
AddStory.method = "AddStory"
AddStory.http2 = False

AddBotStory.service_name = "bale.story.v1.Story"
AddBotStory.method = "AddBotStory"
AddBotStory.http2 = False

AddChannelStory.service_name = "bale.story.v1.Story"
AddChannelStory.method = "AddChannelStory"
AddChannelStory.http2 = False

ReactToStory.service_name = "bale.story.v1.Story"
ReactToStory.method = "ReactToStory"
ReactToStory.http2 = False

CheckLinkValidity.service_name = "bale.story.v1.Story"
CheckLinkValidity.method = "CheckLinkValidity"
CheckLinkValidity.http2 = False

RemoveStory.service_name = "bale.story.v1.Story"
RemoveStory.method = "RemoveStory"
RemoveStory.http2 = False

EditName.service_name = "bale.users.v1.Users"
EditName.method = "EditName"
EditName.http2 = False

EditAbout.service_name = "bale.users.v1.Users"
EditAbout.method = "EditAbout"
EditAbout.http2 = False

EditNickName.service_name = "bale.users.v1.Users"
EditNickName.method = "EditNickName"
EditNickName.http2 = False

EditSex.service_name = "bale.users.v1.Users"
EditSex.method = "EditSex"
EditSex.http2 = False

EditBirthDate.service_name = "bale.users.v1.Users"
EditBirthDate.method = "EditBirthDate"
EditBirthDate.http2 = False

EditMyTimeZone.service_name = "bale.users.v1.Users"
EditMyTimeZone.method = "EditMyTimeZone"
EditMyTimeZone.http2 = False

LoadAvatars.service_name = "bale.users.v1.Users"
LoadAvatars.method = "LoadAvatars"
LoadAvatars.http2 = False

EditAvatar.service_name = "bale.users.v1.Users"
EditAvatar.method = "EditAvatar"
EditAvatar.http2 = False

RemoveAvatar.service_name = "bale.users.v1.Users"
RemoveAvatar.method = "RemoveAvatar"
RemoveAvatar.http2 = False

LoadUsers.service_name = "bale.users.v1.Users"
LoadUsers.method = "LoadUsers"
LoadUsers.http2 = False

LoadFullUsers.service_name = "bale.users.v1.Users"
LoadFullUsers.method = "LoadFullUsers"
LoadFullUsers.http2 = False

GetFullUser.service_name = "bale.users.v1.Users"
GetFullUser.method = "GetFullUser"
GetFullUser.http2 = False

SearchContacts.service_name = "bale.users.v1.Users"
SearchContacts.method = "SearchContacts"
SearchContacts.http2 = False

AddContact.service_name = "bale.users.v1.Users"
AddContact.method = "AddContact"
AddContact.http2 = False

RemoveContact.service_name = "bale.users.v1.Users"
RemoveContact.method = "RemoveContact"
RemoveContact.http2 = False

ImportContacts.service_name = "bale.users.v1.Users"
ImportContacts.method = "ImportContacts"
ImportContacts.http2 = False

GetContacts.service_name = "bale.users.v1.Users"
GetContacts.method = "GetContacts"
GetContacts.http2 = False

ResetContacts.service_name = "bale.users.v1.Users"
ResetContacts.method = "ResetContacts"
ResetContacts.http2 = False

BlockUser.service_name = "bale.users.v1.Users"
BlockUser.method = "BlockUser"
BlockUser.http2 = False

UnblockUser.service_name = "bale.users.v1.Users"
UnblockUser.method = "UnblockUser"
UnblockUser.http2 = False

LoadBlockedUsers.service_name = "bale.users.v1.Users"
LoadBlockedUsers.method = "LoadBlockedUsers"
LoadBlockedUsers.http2 = False

SetUserPrivacyStatus.service_name = "bale.users.v1.Users"
SetUserPrivacyStatus.method = "SetUserPrivacyStatus"
SetUserPrivacyStatus.http2 = False

GetUserFullPrivacy.service_name = "bale.users.v1.Users"
GetUserFullPrivacy.method = "GetUserFullPrivacy"
GetUserFullPrivacy.http2 = False

GetUserPrivacyStatus.service_name = "bale.users.v1.Users"
GetUserPrivacyStatus.method = "GetUserPrivacyStatus"
GetUserPrivacyStatus.http2 = False

GetUsersDefaultCardNumber.service_name = "bale.users.v1.Users"
GetUsersDefaultCardNumber.method = "GetUsersDefaultCardNumber"
GetUsersDefaultCardNumber.http2 = False

CheckNickName.service_name = "bale.users.v1.Users"
CheckNickName.method = "CheckNickName"
CheckNickName.http2 = False

IsNameAllowed.service_name = "bale.users.v1.Users"
IsNameAllowed.method = "IsNameAllowed"
IsNameAllowed.http2 = False

EditUserLocalName.service_name = "bale.users.v1.Users"
EditUserLocalName.method = "EditUserLocalName"
EditUserLocalName.http2 = False

NotifyAboutDeviceInfo.service_name = "bale.users.v1.Users"
NotifyAboutDeviceInfo.method = "NotifyAboutDeviceInfo"
NotifyAboutDeviceInfo.http2 = False

EditMyPreferredLanguages.service_name = "bale.users.v1.Users"
EditMyPreferredLanguages.method = "EditMyPreferredLanguages"
EditMyPreferredLanguages.http2 = False

ChangePhoneNumber.service_name = "bale.users.v1.Users"
ChangePhoneNumber.method = "ChangePhoneNumber"
ChangePhoneNumber.http2 = False

ConfirmPhoneNumber.service_name = "bale.users.v1.Users"
ConfirmPhoneNumber.method = "ConfirmPhoneNumber"
ConfirmPhoneNumber.http2 = False

AddCard.service_name = "bale.users.v1.Users"
AddCard.method = "AddCard"
AddCard.http2 = False

RemoveDefaultCardNumber.service_name = "bale.users.v1.Users"
RemoveDefaultCardNumber.method = "RemoveDefaultCardNumber"
RemoveDefaultCardNumber.http2 = False

ChangeDefaultCardNumber.service_name = "bale.users.v1.Users"
ChangeDefaultCardNumber.method = "ChangeDefaultCardNumber"
ChangeDefaultCardNumber.http2 = False
