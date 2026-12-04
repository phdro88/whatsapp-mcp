from typing import List, Dict, Any, Optional
from mcp.server.fastmcp import FastMCP
from whatsapp import (
    search_contacts as whatsapp_search_contacts,
    list_messages as whatsapp_list_messages,
    list_chats as whatsapp_list_chats,
    get_chat as whatsapp_get_chat,
    get_direct_chat_by_contact as whatsapp_get_direct_chat_by_contact,
    get_contact_chats as whatsapp_get_contact_chats,
    get_last_interaction as whatsapp_get_last_interaction,
    get_message_context as whatsapp_get_message_context,
    send_message as whatsapp_send_message,
    send_file as whatsapp_send_file,
    send_audio_message as whatsapp_audio_voice_message,
    download_media as whatsapp_download_media,
    create_group as whatsapp_create_group,
    set_group_photo as whatsapp_set_group_photo,
    set_group_name as whatsapp_set_group_name,
    get_group_invite_link as whatsapp_get_group_invite_link,
    check_numbers as whatsapp_check_numbers,
    get_group_info as whatsapp_get_group_info
)

# Initialize FastMCP server
mcp = FastMCP("whatsapp")

@mcp.tool()
def search_contacts(query: str) -> List[Dict[str, Any]]:
    """Search WhatsApp contacts by name or phone number.
    
    Args:
        query: Search term to match against contact names or phone numbers
    """
    contacts = whatsapp_search_contacts(query)
    return contacts

@mcp.tool()
def list_messages(
    after: Optional[str] = None,
    before: Optional[str] = None,
    sender_phone_number: Optional[str] = None,
    chat_jid: Optional[str] = None,
    query: Optional[str] = None,
    limit: int = 20,
    page: int = 0,
    include_context: bool = True,
    context_before: int = 1,
    context_after: int = 1
) -> List[Dict[str, Any]]:
    """Get WhatsApp messages matching specified criteria with optional context.
    
    Args:
        after: Optional ISO-8601 formatted string to only return messages after this date
        before: Optional ISO-8601 formatted string to only return messages before this date
        sender_phone_number: Optional phone number to filter messages by sender
        chat_jid: Optional chat JID to filter messages by chat
        query: Optional search term to filter messages by content
        limit: Maximum number of messages to return (default 20)
        page: Page number for pagination (default 0)
        include_context: Whether to include messages before and after matches (default True)
        context_before: Number of messages to include before each match (default 1)
        context_after: Number of messages to include after each match (default 1)
    """
    messages = whatsapp_list_messages(
        after=after,
        before=before,
        sender_phone_number=sender_phone_number,
        chat_jid=chat_jid,
        query=query,
        limit=limit,
        page=page,
        include_context=include_context,
        context_before=context_before,
        context_after=context_after
    )
    return messages

@mcp.tool()
def list_chats(
    query: Optional[str] = None,
    limit: int = 20,
    page: int = 0,
    include_last_message: bool = True,
    sort_by: str = "last_active"
) -> List[Dict[str, Any]]:
    """Get WhatsApp chats matching specified criteria.
    
    Args:
        query: Optional search term to filter chats by name or JID
        limit: Maximum number of chats to return (default 20)
        page: Page number for pagination (default 0)
        include_last_message: Whether to include the last message in each chat (default True)
        sort_by: Field to sort results by, either "last_active" or "name" (default "last_active")
    """
    chats = whatsapp_list_chats(
        query=query,
        limit=limit,
        page=page,
        include_last_message=include_last_message,
        sort_by=sort_by
    )
    return chats

@mcp.tool()
def get_chat(chat_jid: str, include_last_message: bool = True) -> Dict[str, Any]:
    """Get WhatsApp chat metadata by JID.
    
    Args:
        chat_jid: The JID of the chat to retrieve
        include_last_message: Whether to include the last message (default True)
    """
    chat = whatsapp_get_chat(chat_jid, include_last_message)
    return chat

@mcp.tool()
def get_direct_chat_by_contact(sender_phone_number: str) -> Dict[str, Any]:
    """Get WhatsApp chat metadata by sender phone number.
    
    Args:
        sender_phone_number: The phone number to search for
    """
    chat = whatsapp_get_direct_chat_by_contact(sender_phone_number)
    return chat

@mcp.tool()
def get_contact_chats(jid: str, limit: int = 20, page: int = 0) -> List[Dict[str, Any]]:
    """Get all WhatsApp chats involving the contact.
    
    Args:
        jid: The contact's JID to search for
        limit: Maximum number of chats to return (default 20)
        page: Page number for pagination (default 0)
    """
    chats = whatsapp_get_contact_chats(jid, limit, page)
    return chats

@mcp.tool()
def get_last_interaction(jid: str) -> str:
    """Get most recent WhatsApp message involving the contact.
    
    Args:
        jid: The JID of the contact to search for
    """
    message = whatsapp_get_last_interaction(jid)
    return message

@mcp.tool()
def get_message_context(
    message_id: str,
    before: int = 5,
    after: int = 5
) -> Dict[str, Any]:
    """Get context around a specific WhatsApp message.
    
    Args:
        message_id: The ID of the message to get context for
        before: Number of messages to include before the target message (default 5)
        after: Number of messages to include after the target message (default 5)
    """
    context = whatsapp_get_message_context(message_id, before, after)
    return context

@mcp.tool()
def send_message(
    recipient: str,
    message: str
) -> Dict[str, Any]:
    """Send a WhatsApp message to a person or group. For group chats use the JID.

    Args:
        recipient: The recipient - either a phone number with country code but no + or other symbols,
                 or a JID (e.g., "123456789@s.whatsapp.net" or a group JID like "123456789@g.us")
        message: The message text to send
    
    Returns:
        A dictionary containing success status and a status message
    """
    # Validate input
    if not recipient:
        return {
            "success": False,
            "message": "Recipient must be provided"
        }
    
    # Call the whatsapp_send_message function with the unified recipient parameter
    success, status_message = whatsapp_send_message(recipient, message)
    return {
        "success": success,
        "message": status_message
    }

@mcp.tool()
def send_file(recipient: str, media_path: str, caption: str = "") -> Dict[str, Any]:
    """Send a file such as a picture, raw audio, video or document via WhatsApp to the specified recipient. For group messages use the JID.

    Args:
        recipient: The recipient - either a phone number with country code but no + or other symbols,
                 or a JID (e.g., "123456789@s.whatsapp.net" or a group JID like "123456789@g.us")
        media_path: The absolute path to the media file to send (image, video, document)
        caption: Optional text shown with the media, so a single message carries
                 both. Supported for images, videos and documents; audio has no
                 caption field and ignores it.

    Returns:
        A dictionary containing success status and a status message
    """

    # Call the whatsapp_send_file function
    success, status_message = whatsapp_send_file(recipient, media_path, caption)
    return {
        "success": success,
        "message": status_message
    }

@mcp.tool()
def send_audio_message(recipient: str, media_path: str) -> Dict[str, Any]:
    """Send any audio file as a WhatsApp audio message to the specified recipient. For group messages use the JID. If it errors due to ffmpeg not being installed, use send_file instead.
    
    Args:
        recipient: The recipient - either a phone number with country code but no + or other symbols,
                 or a JID (e.g., "123456789@s.whatsapp.net" or a group JID like "123456789@g.us")
        media_path: The absolute path to the audio file to send (will be converted to Opus .ogg if it's not a .ogg file)
    
    Returns:
        A dictionary containing success status and a status message
    """
    success, status_message = whatsapp_audio_voice_message(recipient, media_path)
    return {
        "success": success,
        "message": status_message
    }

@mcp.tool()
def download_media(message_id: str, chat_jid: str) -> Dict[str, Any]:
    """Download media from a WhatsApp message and get the local file path.
    
    Args:
        message_id: The ID of the message containing the media
        chat_jid: The JID of the chat containing the message
    
    Returns:
        A dictionary containing success status, a status message, and the file path if successful
    """
    file_path = whatsapp_download_media(message_id, chat_jid)
    
    if file_path:
        return {
            "success": True,
            "message": "Media downloaded successfully",
            "file_path": file_path
        }
    else:
        return {
            "success": False,
            "message": "Failed to download media"
        }

@mcp.tool()
def create_group(name: str, participants: List[str], topic: Optional[str] = None) -> Dict[str, Any]:
    """Create a WhatsApp group. Creating a group is irreversible for the participants, who are notified immediately - confirm the name and the full participant list with the user before calling this.

    Args:
        name: The group name. Names longer than 25 characters are created truncated
              and renamed to the full name right after, since WhatsApp rejects longer
              names at creation time
        participants: Phone numbers with country code but no + or other symbols
                      (e.g. "5511988881111"), or JIDs (e.g. "5511988881111@s.whatsapp.net").
                      Each number is resolved to the JID WhatsApp actually uses, so a
                      Brazilian mobile written with or without the 9th digit works either
                      way. If any number is not on WhatsApp, no group is created.
                      Your own number is added implicitly and must not be included
        topic: Optional group description

    Returns:
        A dictionary with success status, the group JID, the resulting name, the
        per-participant result, and an invite link when some participant could not
        be added (their privacy settings block being added to groups)
    """
    return whatsapp_create_group(name, participants, topic or "")

@mcp.tool()
def set_group_photo(jid: str, media_path: str) -> Dict[str, Any]:
    """Set the photo of a WhatsApp group. WhatsApp only accepts JPEG here - other formats are rejected.

    Args:
        jid: The group JID (e.g. "120363123456789012@g.us")
        media_path: The absolute path to the JPEG image

    Returns:
        A dictionary containing success status and a status message
    """
    success, status_message = whatsapp_set_group_photo(jid, media_path)
    return {
        "success": success,
        "message": status_message
    }

@mcp.tool()
def set_group_name(jid: str, name: str) -> Dict[str, Any]:
    """Rename a WhatsApp group.

    Args:
        jid: The group JID (e.g. "120363123456789012@g.us")
        name: The new group name

    Returns:
        A dictionary containing success status and a status message
    """
    success, status_message = whatsapp_set_group_name(jid, name)
    return {
        "success": success,
        "message": status_message
    }

@mcp.tool()
def get_group_invite_link(jid: str, reset: bool = False) -> Dict[str, Any]:
    """Get the invite link of a WhatsApp group. Use this to reach people who could not be added directly because of their privacy settings.

    Args:
        jid: The group JID (e.g. "120363123456789012@g.us")
        reset: Whether to revoke the current link and generate a new one (default False)

    Returns:
        A dictionary containing success status and the invite link
    """
    success, result = whatsapp_get_group_invite_link(jid, reset)

    if success:
        return {
            "success": True,
            "invite_link": result
        }
    return {
        "success": False,
        "message": result
    }

@mcp.tool()
def check_numbers(phones: List[str]) -> Dict[str, Any]:
    """Check which phone numbers are registered on WhatsApp and under which JID. Read-only - use it to validate a participant list before creating a group.

    Args:
        phones: Phone numbers with country code (e.g. "5511988881111" or "+55 11 98888-1111")

    Returns:
        A dictionary with a `results` list holding, per number, whether it is
        registered and the canonical JID. The JID may differ from the number
        given: a Brazilian mobile is often registered without the 9th digit.
        Accounts on the LID rollout also come back with a `lid`
    """
    return whatsapp_check_numbers(phones)

@mcp.tool()
def get_group_info(jid: str) -> Dict[str, Any]:
    """Read an existing WhatsApp group. Read-only - use it to confirm who is really in a group after creating it.

    Args:
        jid: The group JID (e.g. "120363123456789012@g.us")

    Returns:
        A dictionary with the group name and a `members` list. Each member
        carries every identity WhatsApp knows for them: `jid` (the one to
        address), plus `phone` and `lid` when available
    """
    return whatsapp_get_group_info(jid)

if __name__ == "__main__":
    # Initialize and run the server
    mcp.run(transport='stdio')