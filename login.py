# Run ONCE on your own laptop. Keep the printed session secret.
from telethon.sync import TelegramClient
from telethon.sessions import StringSession

api_id = int(input("api_id: "))
api_hash = input("api_hash: ").strip()
with TelegramClient(StringSession(), api_id, api_hash) as c:
    print("\nYour groups:")
    for d in c.get_dialogs():
        if d.is_group:
            print(d.id, d.name)
    print("\nTG_SESSION=" + c.session.save())
