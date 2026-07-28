import json
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async
from User.models import tbl_chat, tbl_mentorship_request


class ChatConsumer(AsyncWebsocketConsumer):

    # ================= CONNECT =================

    async def connect(self):

        print("CONNECT METHOD TRIGGERED")

        # Get room name from URL
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'chat_{self.room_name}'

        # Get session
        self.session = self.scope["session"]
        self.uid = self.session.get["uid"]
        self.mid = self.session.get["mid"]

        print("UID:", self.uid)
        print("MID:", self.mid)
        print("Room:", self.room_name)

        # Check login
        if not self.uid and not self.mid:
            await self.close()
            return

        # Extract user & mentor IDs from room
        try:
            self.room_user_id, self.room_mentor_id = self.room_name.split("_")
            self.room_user_id = int(self.room_user_id)
            self.room_mentor_id = int(self.room_mentor_id)
        except:
            await self.close()
            return

        # Security validation
        is_valid = await self.validate_room_access()
        if not is_valid:
            await self.close()
            return

        # Identify sender
        if self.uid:
            self.sender = "User"
        else:
            self.sender = "Mentor"

        # Join group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

        # Send chat history
        old_messages = await self.get_old_messages()

        await self.send(text_data=json.dumps({
            "type": "chat_history",
            "messages": old_messages
        }))

    # ================= DISCONNECT =================

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # ================= RECEIVE =================

    async def receive(self, text_data):
        data = json.loads(text_data)
        message = data.get("message")

        if not message:
            return

        # Save message in DB
        await self.save_message(message)

        # Broadcast to group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "chat_message",
                "message": message,
                "sender": self.sender
            }
        )

    # ================= SEND TO CLIENT =================

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            "type": "new_message",
            "message": event["message"],
            "sender": event["sender"]
        }))

    # ================= DATABASE FUNCTIONS =================

    @sync_to_async
    def validate_room_access(self):
        """
        Allow chat only if mentorship request is accepted
        """
        return tbl_mentorship_request.objects.filter(
            user_id_id=self.room_user_id,
            mentor_id_id=self.room_mentor_id,
            request_status="Accepted"
        ).exists()

    @sync_to_async
    def save_message(self, message):
        tbl_chat.objects.create(
            user_id_id=self.room_user_id,
            mentor_id_id=self.room_mentor_id,
            chat_message=message,
            chat_sender=self.sender
        )

    @sync_to_async
    def get_old_messages(self):
        messages = tbl_chat.objects.filter(
            user_id_id=self.room_user_id,
            mentor_id_id=self.room_mentor_id
        ).order_by("chat_datetime")

        return [
            {
                "message": msg.chat_message,
                "sender": msg.chat_sender,
                "time": msg.chat_datetime.strftime("%H:%M")
            }
            for msg in messages
        ]