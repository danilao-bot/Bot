import os
import discord
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get token and owner ID
TOKEN = os.getenv("DISCORD_BOT_TOKEN")
OWNER_ID_STR = os.getenv("OWNER_ID")

class MyBot(discord.Client):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    async def on_ready(self):
        print(f"Logged in as {self.user} (ID: {self.user.id})")
        print("------")

    async def on_member_join(self, member):
        """
        Event listener for when a member joins the server.
        """
        if not OWNER_ID_STR:
            print("Warning: OWNER_ID is not set in the environment variables.")
            return

        try:
            owner_id = int(OWNER_ID_STR)
        except ValueError:
            print("Error: OWNER_ID is not a valid integer.")
            return

        # Fetch the owner user object
        try:
            owner = await self.fetch_user(owner_id)
        except discord.NotFound:
            print(f"Error: Owner with ID {owner_id} not found.")
            return
        except discord.HTTPException as e:
            print(f"Error fetching owner: {e}")
            return

        # Format the notification message
        message = f"New member joined: @{member.name} (ID: {member.id})"

        # Send DM to the bot owner
        try:
            await owner.send(message)
            print(f"Sent DM to owner about {member.name} joining.")
        except discord.Forbidden:
            print("Error: Cannot send DM to owner. They might have DMs disabled.")
        except discord.HTTPException as e:
            print(f"Error sending DM: {e}")

def main():
    if not TOKEN:
        print("Error: DISCORD_BOT_TOKEN is not set in the environment variables.")
        return

    # Set up intents
    intents = discord.Intents.default()
    # Required to receive member join events
    intents.members = True

    client = MyBot(intents=intents)
    client.run(TOKEN)

if __name__ == "__main__":
    main()
